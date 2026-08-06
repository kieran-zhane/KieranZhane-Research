# UK-2 attack register, adversarial protocol v2

Written by the ADVERSARY, 2026-08-06, before any v2 analysis is run.
APPEND-ONLY from this point. Amendments are appended with reasons, never overwritten.

Target journal: Energy Policy. Paper recorded SUBMISSION READY with a finished manuscript
and a journal-formatted .docx.

## Blindness declaration

The ADVERSARY read `manuscript/MANUSCRIPT.md`, `RESULTS.md`, `BLOCKERS.md`,
`audit/AUDIT.md`, `manuscript/cover-letter.md`, `README.md`, `requirements.txt`,
`data/raw/MANIFEST.md` (listing only), the three files under `manuscript/red-team/`, the
abstract text of `manuscript/UK02.docx`, and the column schema plus committed values of
`data/processed/census_quarterly.csv` and the header rows of the other five processed
CSVs and of `data/raw/ofgem_active_domestic_suppliers.csv`.

The ADVERSARY did NOT open `code/01_download.py`, `code/01b_compile_events.py`,
`code/02_clean.py`, `code/03_analysis.py`, `code/04_figures.py`,
`code/05_palette_check.py`, `code/06_redteam_analysis.py`, or
`manuscript/visual-abstract.py`. One structural query was run over `code/` using
`grep -rl` (filenames only, no content returned) to establish whether the paper imports
shared-workspace modules; it returns no matches. There is no `results/` directory in this
workspace, so no results object was opened. Nothing forbidden was read.

Data values were computed directly from committed CSVs where a structural fact had to be
established rather than assumed. Those computations are reported in Part 2 and are facts
about the data, not about the analysis.

---

## Part 1. Audit of the existing attacks

Seven things in this workspace are presented as adversarial tests. Two were capable of
returning a verdict against the claim they tested. One of those two fired, and it is the
reason the paper's headline was rewritten from a cap claim to a backward-pricing claim.
Four were incapable, truncated, or read in a direction no outcome could have contradicted.
The seventh is not an attack at all: it is a defect.

### P1. M4, the spark-spread "falsification check". NOT CAPABLE. Signature: a control world that does not embody the falsity of the claim.

Methods section 5.1 registers M4 as "a generation-margin falsification check (retail
suppliers do not earn the spark spread)". No falsification condition was written as a
number. The check returned a hazard ratio of 1.42 (1.12 to 1.81), p = 0.003, a significant
positive association, and section 6.2 reads that outcome as "positively associated with
hazard but is not the retail mechanism". A null would plainly have been read as confirming
that only the retail margin matters. Both outcomes were pre-read as consistent with the
paper, so no dataset could have moved it. The construction is also wrong for its stated
purpose: a spark spread over the same forty quarters is a correlated market series, not a
world in which the margin claim is false. M4 is reported for EOQ only, so it does not even
run on the convention the paper leads with. Superseded by A5.

### P2. The identification simulation, gas-only against margin-only DGP. CAPABLE. The best-constructed test in the file, with two qualifications.

Two thousand draws under a gas-only data-generating process return the observed M2
configuration with both terms significant in 0 of 2,000; two thousand under a margin-only
process return the sign pattern 53.2 per cent of the time. That is a genuine pair of
controls in the protocol's sense, a false world and a true world, and it is the only
attack in the workspace that carries both. Two qualifications the ANALYST must record.
First, the SURVIVES control fires only 53.2 per cent of the time, so the test has close to
coin-flip power and one realisation could not have discriminated on its own. Second, the
statistic it discriminates on is the M2 joint sign configuration, and the paper states
five times that M2 must never be quoted as a gradient; so the simulation licenses a
direction claim about signs and does not adjudicate the abstract's comparative claim that
the hazard tracks the margin "not the price level". A1 supplies the missing adjudication.

### P3. The momentum horse race. CAPABLE, and it fired against the paper.

This is real adversarial work and it produced the Rev 3 rewrite. Two defects remain.
No falsification condition was fixed in advance: the verdict "momentum fits at least as
well" was adjudicated after the AIC values were in hand, and "at least as well" is a rule
that accommodates any outcome short of a large margin win. And Table 4 describes the
comparison as "one parameter apiece" while Methods section 5.1 states that the margin
covariate is "accompanied by a cap-in-force dummy so the margin coefficient is identified
within the cap era", which cannot both be true of the full-sample race. The ANALYST must
print the fitted parameter count beside every AIC in the enumeration required by A1.

### P4. The regulatory-residual test. NOT CAPABLE as used. Signature: absence of power converted into evidence of absence.

The abstract says "the allowance's regulatory-specific component carries no hazard signal
(p = 0.70)". The cover letter calls it "a precise null of hazard ratio 0.90". The interval
is 0.512 to 1.565 per 500 GBP/yr, which admits a 49 per cent hazard reduction and a 57 per
cent increase. Nothing in RESULTS.md establishes that the design could have detected a
regulatory-specific effect of any size. The programme's own standard for reading a null is
UK-36, whose deprivation gradient fires at 2.04 and thereby licenses its label-gradient
null. No analogue exists here. This null carries the paper's entire re-attribution from
the cap to backward pricing, so it is load-bearing and untested. Registered as A4.

### P5. The leave-out-crisis test. CAPABLE in principle, one point of a 414-point space, and not blind.

Dropping 2021 Q3 to 2022 Q1 returns 1.665 and 1.679. The window was supplied by referee 2,
who states in the same report that he had already computed both values, so the ANALYST
confirmed a number the proposer already held. One deletion was reported; the pipeline can
vary the deletion over every contiguous window in the panel. No threshold was registered
that any outcome could have breached. Registered as A3.

### P6. The scan correction. PARTIALLY CAPABLE. Signature: a factorial that truncates the dimension.

The window was chosen post hoc in two dimensions, start month and length. The Bonferroni
correction enumerates 114 windows, which is start months at a length fixed at seven. The
length is not corrected. The full space is 7,260 windows. This does not on its face
threaten a p of order 1e-17, but the claim "the observed window is the argmin of the scan"
is a claim about a space one dimension smaller than the space the window was chosen from.
Registered as A6.

### P7. The composition control. NOT AN ATTACK. It is a defect, and it is the finding of this register.

Section 6.4 adds "the share of active suppliers that are post-2015 net entrants still
trading" and reports that it improves fit by 14.7 AIC, strengthens the margin gradient
from 2.73 to 5.69, and interacts with the margin at p = 1.2e-4, all of which the abstract
carries. In `data/processed/census_quarterly.csv` the entrant-pool count equals
max(0, N - 40) in all forty quarters on both exposure conventions, at zero absolute
deviation, where N is the active-supplier count that is the model's own offset and 40 is
the December 2015 snapshot. The covariate contains no cohort information of any kind. See
Part 2. Registered as A2.

### Also recorded, not counted in the seven

- Referee 2's post-2022 Q4 regime dummy check is capable and survived (M2a plus regime
  2.82). It appears in the referee report and in no table of RESULTS.md or the manuscript.
- `audit/AUDIT.md` verifies Rev 1 numbers (M2a 2.82, margin anchor -1,058) and says so;
  referee 2 re-ran Rev 2. Byte-identical reproduction is not falsification and is not
  counted here as an attack.
- Withdrawal sweep is incomplete. `README.md` still carries the withdrawn causal working
  title "When the Spark Spread Kills: Predicting Energy-Supplier Failure from Public
  Market Data" and the withdrawn early-warning framing. `manuscript/cover-letter.md` still
  says "backward priced revenue rigidity kills unhedged retailers", which audit correction
  C3 removed from the manuscript, and calls the residual null "precise".
- Manuscript against RESULTS.md: eight headline figures checked (2.73 and 1.950 to 3.822;
  1.665 and 1.679; 3.305 and 3.756; 1.651 at p = 0.00012; 0.895 at p = 0.70; 5.693;
  2.155; scan-corrected 1.72e-17). All agree. Unlike UK-16, this abstract is not wrong on
  its face. Two labelling faults: Table 5's column "Entrant pool (SOQ)" carries counts
  9, 4, 0, 0 while the caption defines the quantity as a share (9 of 49 is 18.4 per cent,
  not 9); and section 6.4's "three quarters within 50 GBP/yr of one another" is 51 GBP/yr
  on the paper's own values (-975.5 to -925.1).

---

## Part 2. The structural fact that Attack A2 rests on

Computed from `data/processed/census_quarterly.csv`, committed data, no analysis code
opened. For every one of the forty quarters 2016 Q1 to 2025 Q4, and on both conventions:

    entrant_pool      == max(0, active_suppliers     - 40)     exactly, max |deviation| 0
    entrant_pool_soq  == max(0, active_suppliers_soq - 40)     exactly

40 is the December 2015 snapshot of the same Ofgem series. The covariate the paper enters
"per 10 percentage points" is therefore max(0, 1 - 40/N), a clipped, monotone, deterministic
function of the exposure count N that already enters the model as log N in the offset.

Three consequences, none of which requires knowing what the code does.

1. The 14.7 AIC gain attributed to composition is a gain from relaxing the unit exposure
   elasticity the offset imposes. It is not evidence of a cohort.
2. "By 2022 Q1 the entrant-pool proxy is exactly zero, the thinly capitalised entry-wave
   cohort having failed" is the statement N <= 40. It is arithmetic about a supplier count,
   not depletion of an identified cohort. The proxy is also zero in every one of the
   sixteen quarters from 2022 Q1 to 2025 Q4, so within the model it is a pre-2022
   indicator multiplied by a monotone function of N, non-zero in 23 of 40 quarters.
3. The margin-by-frailty interaction of 1.651 is a margin-by-f(N) interaction. The
   economics the abstract states, "the margin bites hardest when the susceptible pool is
   frail", is not what the covariate can carry.

This is the batch A shared-defect class arriving by a different route. In UK-M1 to UK-M4
one function made every regime boundary also a vintage displacement. Here one series, the
Ofgem portal active-supplier census, is used three times over: as the offset, as the
EOQ/SOQ convention that moves every headline (17.6 against 23.2), and as the composition
covariate. One defect in it moves all three in the same direction.

---

## Part 3. Registered attacks

House rules for every attack below: shared venv
`_shared-credit-data/.venv/bin/python`, SEED = 0, Python only, public data only, real
computed numbers only. Candidate spaces are enumerated programmatically from the files
named; no attack below contains a hand-written candidate list. Every script prints the
winning and losing cell beside every reported number. Controls are 2,000 draws unless
stated, and an attack whose OVERTURNED control does not return OVERTURNED in at least
95 per cent of draws, or whose SURVIVES control does not return SURVIVES in at least
95 per cent of draws, is INADMISSIBLE and its claim is recorded UNTESTED, which is not the
same as true.

### A1. The abstract's comparative claim, adjudicated on the paper's own criterion

CLAIM ATTACKED. Abstract and Highlight 3 and cover letter: "the failure hazard tracks the
margin between the regulated cap allowance and contemporaneous wholesale cost, not the
price level: the hazard ratio is 2.73 per 500 GBP/yr of margin decrease".

CONFOUND. The paper adjudicates margin against momentum by non-nested AIC of separate
single-covariate Poisson models (Table 4) and demotes the cap on that criterion. It never
applies that criterion to the arm the abstract actually denies. M1 (gas alone) is estimated
and strongly significant at 4.67 (2.00 to 10.87), and its AIC appears nowhere in the
manuscript or RESULTS.md. Within the cap era the paper's own reparameterisation puts
market cost at 3.095 (2.134 to 4.489), p = 2.6e-9, and rejects the equal-and-opposite
restriction at p = 0.0033, which says the fixed-weight margin is imposed rather than found.
The comparative claim is therefore asserted on a criterion the paper uses everywhere else
and withholds here.

COMPUTATION. Enumerate the covariate space programmatically as the market, allowance and
margin numeric columns of `data/processed/census_quarterly.csv`, discovered by dtype and
by the pipeline's own constructed families rather than listed: the level family
(`gas_gbp_mwh`, `elec_gbp_mwh`, `market_wholesale_cost_gbp`, `spark_central_gbp_mwh`,
`cap_wholesale_gbp`), the backward-looking family (`momentum_gap6_gbp`,
`momentum_gap12_gbp`) and the margin (`cap_squeeze_gbp`). Cross with the two exposure
conventions the pipeline carries (`active_suppliers`, `active_suppliers_soq`) and the two
samples it uses (full 2016 Q1 to 2025 Q4; cap era 2019 Q1 onward). In each cell fit
`y ~ offset(log N) + 1 + z` with z standardised to unit standard deviation, and hold the
parameter count identical across all covariates within a cell (run the panel twice, once
with the cap-in-force dummy in every model and once with it in none, and report both).
Print AIC, hazard ratio, p, and parameter count for every covariate in every cell.

FALSIFICATION CONDITION.
- OVERTURNED if, on the primary cell (SOQ, full sample, matched parameter count), the
  minimum AIC over the pure price-level covariates (`gas_gbp_mwh`, `elec_gbp_mwh`,
  `market_wholesale_cost_gbp`, none of which contains the allowance) is less than or equal
  to the AIC of `cap_squeeze_gbp`, that is delta AIC <= 0.0.
- WEAKENED if 0.0 < delta AIC <= 2.0 on the primary cell, or if either condition holds on
  the cap-era cell.
- SURVIVES only if `cap_squeeze_gbp` beats every pure price-level covariate by more than
  2.0 AIC in all four cells.

CONTROL, OVERTURNED. Simulate count panels from a Poisson DGP whose log hazard is linear
in standardised `market_wholesale_cost_gbp` alone, using the observed offsets and calibrated
to 51 total events, so the claim "not the price level" is FALSE by construction. The
enumeration must return OVERTURNED in at least 95 per cent of 2,000 draws.

CONTROL, SURVIVES. The same simulation with log hazard linear in standardised
`cap_squeeze_gbp` alone, so the claim is TRUE by construction. The enumeration must return
SURVIVES in at least 95 per cent of 2,000 draws.

### A2. The composition and frailty claim: the covariate is a function of the offset

CLAIM ATTACKED. Abstract: "The gradient bites harder when the pool of thinly capitalised
entrants is large (interaction p = 1.2e-4); by 2022 Q1 that pool was empty, resolving the
apparent 2022 counterexample." With it, section 6.4's AIC gain of 14.7, the strengthening
of the margin to 5.693 (2.688 to 12.058), the entrant-share term at 2.155, and section
6.3's "fairest race" in which margin and momentum become indistinguishable only once this
control is added (91.3 against 90.7).

CONFOUND. Established in Part 2 from committed data: the covariate is max(0, N - 40)/N,
a deterministic monotone function of the exposure count. Any fit gain is a relaxation of
the offset's unit-elasticity restriction; any interaction is a margin-by-f(N) interaction;
"the pool was empty" is N <= 40.

COMPUTATION, three parts.
(i) Exposure-elasticity placebo. Refit the section 6.4 additive and interaction models
    with the entrant-pool share replaced by `log(active_suppliers_soq)` entered as a free
    covariate with the offset retained, and separately by `-40/active_suppliers_soq`.
    Record AIC, margin hazard ratio, and interaction p.
(ii) Arbitrary-baseline family, derived not listed. Enumerate baselines b as the distinct
    values of the `Total` column of `data/raw/ofgem_active_domestic_suppliers.csv`
    (57 snapshots, 37 distinct integers spanning 10 to 70; the pipeline's own choice of 40
    is one member and is not privileged). For each b build pool_b = max(0, N - b)/N and
    refit both models. Record the fraction of baselines with interaction p < 0.05 and the
    AIC distribution, printing b beside each.
(iii) Cohort-content comparator. Build a covariate that is not a function of N alone:
    cumulative `entries` since 2016 Q1 divided by N, using the entries column only with no
    exit subtraction, which carries entry-cohort information. Record whether the additive
    and interaction results hold on it.

FALSIFICATION CONDITION.
- OVERTURNED if BOTH (a) the free `log(N_soq)` placebo attains AIC <= 93.3, that is within
  2.0 of the reported composition model's 91.3, AND (b) at least 50 per cent of the 37
  derived baselines return interaction p < 0.05.
- WEAKENED if exactly one of (a) or (b) holds, or if (iii) returns interaction p > 0.05.
- SURVIVES only if the `log(N_soq)` placebo is worse than 91.3 by more than 2.0 AIC AND
  fewer than 20 per cent of the 37 baselines reach interaction p < 0.05.

CONTROL, OVERTURNED. Synthetic panel on the observed offsets and observed margin series,
counts from log mu = log N + b0 + b1 x margin + g x log N with g = 0.5 and NO cohort
structure of any kind, calibrated to 51 events. The claim is FALSE by construction. The
attack must return OVERTURNED in at least 95 per cent of 2,000 draws.

CONTROL, SURVIVES. Synthetic panel in which a true frailty share f is a permuted copy of
the observed share (marginal distribution preserved, association with N destroyed), counts
from log mu = log N + b0 + b1 x margin + b2 x f + b3 x margin x f with b3 = log(1.651).
The claim is TRUE by construction. The attack must return SURVIVES in at least 95 per cent
of 2,000 draws.

### A3. "Survives excluding the crisis window entirely"

CLAIM ATTACKED. Abstract and Highlight 4: "survives excluding the crisis window entirely
(1.66 to 1.68, p < 0.001)". Section 6.2: "the gradient is thus identified out of the
ordinary quarterly variation of the decade, not only out of the crisis".

CONFOUND. One deletion window was reported. The retained sample still contains 2022 Q3
(margin -925.1, one failure) and the 2022 Q4 to 2023 Q2 surplus quarters, so the "ordinary
variation" that identifies 1.665 may be the same episode's shoulder plus the surplus arm
that the split specification shows is insignificant on its own (0.245, p = 0.11).

COMPUTATION. Enumerate all contiguous quarter windows of length 1 to 12 in the 40-quarter
panel, programmatically: 414 windows. For each, refit M2a exactly as specified (signed
margin per 500 GBP/yr, cap-in-force dummy, offset log `active_suppliers_soq`, HC0) on the
complement, recording hazard ratio, 95 per cent interval, p, quarters retained and events
retained. The enumeration identifies without any hand-written list the subfamily of
windows of length 3 to 8 that contain 2021 Q4, which are the admissible alternative
definitions of "the crisis". Print the least-favourable window beside every number.

FALSIFICATION CONDITION.
- OVERTURNED if, over the derived subfamily (length 3 to 8, containing 2021 Q4), at least
  25 per cent of windows return a 95 per cent interval containing 1.0, or if the minimum
  hazard ratio over that subfamily is below 1.00.
- WEAKENED if the minimum hazard ratio over that subfamily is below 1.20, or if any window
  of length 5 or less leaves at least 15 events and returns p > 0.05.
- SURVIVES if every window in the subfamily returns a hazard ratio of at least 1.20 with
  p < 0.05.

CONTROL, OVERTURNED. Counts regenerated from a DGP in which the margin acts only inside
2021 Q3 to 2022 Q1 and the hazard is flat elsewhere, so "survives excluding the crisis" is
FALSE by construction. The enumeration must return OVERTURNED in at least 95 per cent of
2,000 draws.

CONTROL, SURVIVES. Counts regenerated from a DGP with a constant margin effect of
log(1.665) in all forty quarters. The enumeration must return SURVIVES in at least 95 per
cent of 2,000 draws.

### A4. The null that carries the re-attribution: power of the regulatory-residual test

CLAIM ATTACKED. Abstract: "the allowance's regulatory-specific component carries no hazard
signal (p = 0.70)". Section 6.3: "in every specification the cap-specific component of the
allowance is a precise zero". Cover letter: "a precise null of hazard ratio 0.90".

CONFOUND. 0.895 with an interval of 0.512 to 1.565 is not a precise zero, and the design's
ability to detect a regulatory-specific effect has never been demonstrated. Note the
direction: if this attack fires, it does not restore the cap claim, it removes the
licence for the paper's central re-attribution and returns cap-specificity to open.

COMPUTATION. Minimum detectable effect on the observed design. Hold the observed offsets,
the momentum-6m series, and the regulatory residual produced by the same auxiliary
regression (R-squared 0.513). Derive the effect grid programmatically as
theta in {0.1, 0.2, ..., 1.0} times the estimated momentum log coefficient, so the grid is
set by the design rather than chosen. At each grid point simulate 2,000 count panels from
a DGP containing momentum at its estimated coefficient and the residual at theta, refit
the joint model unchanged, and record the rejection rate at alpha = 0.05. Report the
smallest theta reaching power 0.80, converted to a hazard ratio per 500 GBP/yr.

FALSIFICATION CONDITION.
- OVERTURNED (the abstract's "no hazard signal" is not licensed and the sentence becomes
  untested) if the minimum detectable hazard ratio at 80 per cent power exceeds 1.50, or
  equivalently if power at theta = 0.5 times the momentum coefficient is below 0.80.
- WEAKENED if the minimum detectable hazard ratio lies in 1.30 to 1.50 inclusive.
- SURVIVES if the minimum detectable hazard ratio is below 1.30.

CONTROL, OVERTURNED. Repeat the whole computation with the regulatory residual replaced by
a series of one tenth its variance, a design that by construction cannot detect the effect.
The attack must return a minimum detectable hazard ratio above 1.50, that is OVERTURNED,
in at least 95 per cent of 2,000 repetitions.

CONTROL, SURVIVES. Repeat with the residual variance multiplied by ten, a design that by
construction can. The attack must return a minimum detectable hazard ratio below 1.30,
that is SURVIVES, in at least 95 per cent of repetitions. Together these establish that the
statistic tracks design information rather than returning a constant, which is what P1
failed to do.

### A5. Does the design discriminate at all? A derived placebo battery replacing M4

CLAIM ATTACKED. Section 6.2 and abstract, that the regulated margin is the state variable;
and Methods section 5.1's presentation of M4 as a falsification check.

CONFOUND. Fifty-one events, twenty-six of them in three quarters, and 31 to 33 per cent of
the total fitted Poisson mass in two quarters. Any market series that moves sharply in
2021 will correlate with the count. Unless the design can be shown to reject series that
are not the retail margin, "the margin is significant" carries little information. M4
itself already returns 1.42 at p = 0.003 on a quantity retail suppliers do not earn.

COMPUTATION. Derive the placebo space programmatically from the raw files the pipeline
downloaded, not from a list: every numeric column of `ofgem_spark_dark_spreads.csv`,
`ofgem_elec_day_ahead_monthly.csv`, `ofgem_gas_day_ahead_monthly.csv` and
`ofgem_prepayment_cap_prices.csv`, aggregated to quarters by the pipeline's own monthly
mean rule, each entered at level and at the pipeline's own 6-month and 12-month backward
momentum transform. Add four content-free ex-ante time functions: linear quarter index,
its square, log quarter index, quarters since cap start. Fit the single-covariate Poisson
model per covariate, standardised, offset log `active_suppliers_soq`, HC0, full sample and
cap era. Report the count with p < 0.05, the count within 2.0 AIC of `cap_squeeze_gbp`, and
the names.

FALSIFICATION CONDITION.
- OVERTURNED if at least 2 covariates that contain no cap allowance and are not the
  regulated margin attain AIC <= AIC(`cap_squeeze_gbp`) + 2.0 on the primary cell, or if
  any of the four content-free time functions does.
- WEAKENED if at least 50 per cent of the derived market placebos reach p < 0.05.
- SURVIVES if fewer than 2 non-retail covariates come within 2.0 AIC and no time function
  does.

CONTROL, OVERTURNED. Append to the battery one synthetic covariate equal to the margin plus
Gaussian noise at 5 per cent of the margin's standard deviation, which by construction fits
as well as the margin, so the "only the margin fits" reading is FALSE. The battery must
flag it and return OVERTURNED in at least 95 per cent of 2,000 draws.

CONTROL, SURVIVES. Run the entire battery on synthetic count panels generated from a
margin-only DGP with the observed offsets and the observed crisis concentration preserved.
The battery must return SURVIVES in at least 95 per cent of 2,000 draws.

### A6. The scan correction corrects one of the two dimensions the window was chosen in

CLAIM ATTACKED. Abstract and Table 2: "scan-corrected p = 1.7e-17", "a rate 17.6 times
higher"; section 6.1: "the observed window is the argmin of the scan".

CONFOUND. The window was chosen post hoc in start month and in length. The correction
enumerates 114 windows, which is start month at a length fixed at seven.

COMPUTATION. Enumerate all (start, length) month windows over the 120-month panel,
programmatically: 7,260. Compute the exact binomial p for each on SOQ supplier-month
exposure and Bonferroni-correct over 7,260. Report the argmin window, its rate ratio, its
corrected p, and the corrected p of the paper's own August 2021 to February 2022 window.

FALSIFICATION CONDITION.
- OVERTURNED if the fully corrected p for the paper's window exceeds 0.05, or if the argmin
  over the full space has a rate ratio at least 2.0 times the reported 17.6 while 17.6 is
  presented as the concentration.
- WEAKENED if the argmin over the full space is not the paper's seven-month window, so that
  "the observed window is the argmin of the scan" is a statement about a truncated space.
- SURVIVES if the paper's window is the argmin over all 7,260 and its corrected p stays
  below 1e-10.

CONTROL, OVERTURNED. Permutation panels in which the 51 failure months are reassigned
uniformly at random over the 120 months, so concentration is FALSE by construction. The
full scan must return corrected p > 0.05 in at least 95 per cent of 2,000 permutations.

CONTROL, SURVIVES. Synthetic panels placing 26 of 51 failures inside a randomly chosen
seven-month window. The full scan must return corrected p < 1e-10 in at least 95 per cent
of 2,000 draws.

---

## Part 4. Claims deliberately not attacked, and why

- The census itself (56 events, 51 domestic, the Solarplicity and Toto corrections, the
  exact match to the NAO's 28 plus Bulb). Verified by an independent audit against archived
  and live Ofgem primary pages, event by event, and reconciled to external ground truth.
  This is the paper's most durable contribution and no attack registered here bears on it.
- The named-subsample Kaplan Meier and Cox results. Already reported as corroborative on
  9 of 51 events with a stated notability-selection mechanism and a knife-edge S(10y).
  An attack could only re-establish what the paper already concedes.
- Reproducibility. Confirmed byte-identical twice, once by the audit on Rev 1 and once by
  referee 2 on Rev 2. Reproduction is not the question v2 asks.

## Part 5. Note to the ANALYST

Do not alter any falsification condition. If an attack cannot be implemented as written,
record why and return it to the ADVERSARY for an appended amendment. Print the winning and
losing cell beside every reported number in A1, A2, A3 and A5. Write intermediates larger
than 50 MB outside `results/`.
