# UK-36 attack register, v2

ADVERSARY register under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, section 2 in
particular. Registered 2026-08-06. **Append-only after this line.** Amendments go
at the foot with a date and a reason and never overwrite what is above.

---

## 0. Blindness declaration

Read to write this register:

- `00-strategy/ADVERSARIAL-PROTOCOL-V2.md` and `00-strategy/WAVE3-VERIFICATION-FINDING.md`, in full
- `SPEC.md`, `STAGE0.md`, `RESULTS.md`, all in full (permitted by the commissioning instruction)
- `data/raw/MANIFEST.md` in full
- the header line and row count of every file in `data/processed/`, and nothing else from those files
- `05-paper-workspaces/UK37-possession-funnels-intl/attacks/ATTACK-REGISTER-MEASUREMENT.md`, first 80 lines, for house format only

Not opened: `code/` in any part, including `06_g2_panels_headline.py`,
`07_g2_attack.py`, `11_nl_g2_leg.py` and `g2_common.py`; `results/` in any part;
`manuscript/MANUSCRIPT.md`. No value was read in association with any row key and
nothing was computed from data. The numbers quoted below as thresholds are taken
from `RESULTS.md`, which the commissioning instruction places inside the
permitted set.

Column inventory relied on, from `data/processed/` header lines only:

- `sample_ew.csv`: la_code, year, mortgage_claims, share_efg, share_efg_gas, offgas_share, n_certs, n_certs_gas, households, depriv_pctile, nation
- `sample_scotland.csv`: la_name, fy, insolvencies, rate_per_10k_adults, adult_pop, year, key, share_efg, share_efg_gas, offgas_share, n_certs, n_certs_gas, share_dz_most_deprived_quintile, mean_rank_pct
- `sample_france.csv`: dep_code, year, dossiers_implied, share_efg, share_efg_gas, offgas_share, n_certs, n_certs_gas, pop21, median_std_living_eur, poverty_rate_pct, income_z, poverty_z
- `sample_netherlands.csv`: gemeente_code, year, wsnp_entries, households, income, woz, share_efg, certificates_woning, is_live_2026, offgas_share, income_z, woz_z
- `ew_epc_la_year_band_fuel.csv`, `sc_epc_la_year_band_fuel.csv`: area, ly, band, fuel, n
- `nl_labels_by_gemeente_2026vintage.csv`: gemeente_code, is_live_2026, certificates, certificates_woning, e_or_worse_woning, share_e_or_worse_woning, and one column per band
- `nl_labels_by_pc4.csv`: pc4, certificates, e_or_worse, share_e_or_worse, per-band columns, blank_band

---

## 1. Diagnosis: the three attacks that could not fail

The independent verification recorded three attacks on this paper as structurally
incapable of producing a result contradicting the claim they were said to test.
No paper-level verification report exists in this workspace, so the three are
identified from the record itself: `SPEC.md` section "Pre-specified attack",
and the attack rungs, controls and audits reported in `RESULTS.md`. Each is
named with the defect class from protocol v2 section 2.

### U1. The confound ladder S0 to A1 to A2 to S3. Defect: no falsification condition; the attack's output is adopted as the claim.

`SPEC.md` line 45 registers the attack as: "The gradient is reported with and
without deprivation-decile x year controls ... and the abstract statistic is the
conditional one." That sentence removes the possibility of failure. The attack
computes a number and the paper then defines its headline to be that number.
There is no value the ladder could return that would be recorded as OVERTURNED,
because the claim is whatever the top rung says. The record proves the point:
the fuel control reversed the sign of the headline, from 0.949 to 1.198 in
England and Wales, and the verdict recorded in `RESULTS.md` is "WEAKENED,
drastically", with the reversed estimate promoted to the abstract. A test that
returns WEAKENED when it reverses the sign of the thing it tests would have
returned WEAKENED for any other value too. This is the verdict-written-in-advance
class: the outcome field was fixed before the arithmetic.

### U2. The least favourable cut. Defect: candidate list written by hand, and the direction of failure under the analyst's control.

`RESULTS.md` prints one least-favourable cut per country and each is a different
kind of cut: England and Wales the 2022-2025 crisis window at S3, Scotland the
within-gas rung with both confounds, France the 2024 edition alone at S3, the
Netherlands the 2022-2024 window at S3. That is four hand-chosen cells, not a
minimum over an enumerated space, and protocol v2 names hand-written candidate
lists as the single most frequent defect in this programme. The deeper problem is
directional. The claim being defended is "no country's conditional gradient
survives its least favourable cut". Every additional thin cut an analyst chooses
to add can only lower the minimum, so every act of searching harder makes the
claim safer. Falsification would require the analyst to fail to find a bad cut in
a space they enumerate themselves. That is not a test. It is also the UK-35
truncation risk in a new place: the printed cells span windows and rungs but not,
for instance, the deprivation-measure dimension (mean rank against
most-deprived-quintile share) or the offset dimension, which the pipeline varies.

### U3. The Dutch gemeente-vintage audit at 99.9977 per cent. Defect: algebraic near-identity, evaluated on the population the rule does not touch.

The reassignment rule sends a certificate on a defunct municipality code to the
modal live code among certificates sharing its four-digit postcode district. The
audit reported in `RESULTS.md` applies that rule to the 5,228,989 certificates
whose municipality is already known and finds it reproduces the known value
99.9977 per cent of the time. Two things make that number unable to be anything
else. First, Dutch PC4 districts nest inside municipalities almost everywhere, so
"the modal municipality of my own postcode district" is my own municipality by
construction. Second, each audited certificate is itself a member of the mode it
is being compared against, and in a district of a few thousand certificates it
votes for its own answer. The statistic therefore measures the nesting of the
Dutch postcode geography, not the fitness of the rule. It is also computed on
exactly the population the rule never moves; the 503,140 certificates it does
move sit on defunct codes, which are the pre-merger districts where nesting is
most likely to have broken. An audit that is a property of the geography and is
silent on the treated population cannot return a failing verdict.

### Two more that should be treated as the same class

Not counted in the verifier's three, recorded here because the repair must cover
them. (a) The positive controls in Findings 5 and 7a. A deprivation or income
regressor is the outcome's own strongest determinant and will fire in any
administrative distress count; firing on deprivation licenses nothing about the
label exposure, which `RESULTS.md` itself concedes. The pass criterion is also
unwritten: Scotland returned p 0.13 and was recorded as passing on direction
alone, so both a significant and a non-significant result were admissible.
(b) The I-squared 0.00 homogeneity check used to say the Dutch estimate "is not
in tension with" the English. Inverse-variance weighting gives a leg with an MDE
of 1.383 almost no weight and almost no contribution to Q, so adding it can only
push I-squared down. Homogeneity there is an algebraic consequence of imprecision.

---

## 2. Pruning: what the paper stands on

The verified claim set was 78. Seventy-eight claims is itself the finding that the
paper asserts more than it establishes. Nine claims are kept. Everything else is
dropped now, at no cost, rather than defended and lost later.

### Kept, C1 to C9

- **C1.** At the year-fixed-effects-only rung the area-level label x distress rate ratio per +10 percentage points of E-or-worse share is not positive in any of the four countries, and the English and French intervals exclude a rate ratio of 1.15.
- **C2.** In England and Wales, conditioning on off-gas composition moves the estimate from below one to above one, while conditioning on deprivation alone does not; the operative confounder is heating fuel, not deprivation.
- **C3.** After both confounds the conditional gradient has a 95 per cent interval excluding one in one of the four countries only.
- **C4.** Within mains-gas-heated dwellings, the English and Scottish conditional estimates lie on opposite sides of one and their intervals do not overlap.
- **C5.** The English conditional gradient is not larger in the 2022-2025 energy-price window than before it.
- **C6.** The French null is informative against gradients above roughly 1.08 per 10 percentage points; the Scottish and Dutch nulls are not informative against a gradient the size England and Wales reports.
- **C7.** The Dutch estimate is not an artefact of the gemeente-vintage reassignment or of the CBS suppression rule.
- **C8.** No sub-national machine-readable Irish distress outcome exists in the audited open sources, so the Irish leg contributes no gradient row.
- **C9.** The minimum conditional estimate over the mechanically enumerated cut space, with the winning cut printed beside it, is the abstract's number for each country.

### Dropped, with the reason

- **D1.** Every pooled figure, fixed-effect and random-effects, including the pooled S3 of 1.079. `SPEC.md` line 48 says the cross-country comparison is a replication table and never a pooled regression, and then `RESULTS.md` pools by inverse-variance meta-analysis. Possession claims, personal insolvencies, surendettement filings and WSNP entries are four different institutions; a weighted average of them has no estimand. The replication table survives; the pool does not.
- **D2.** The I-squared 0.00 homogeneity claim and "the Dutch point estimate is not in tension with the English". Unfailable, see U3(b).
- **D3.** "The Netherlands agrees with the cross-country null." With an MDE of 1.383 at S3 and 1.853 at the least favourable cut, that leg cannot agree or disagree. It is uninformative and should be reported as such.
- **D4.** "The size of the fuel correction is a property of the national heating stock and is predictable in advance from it." The paper's own table contradicts it: France has the highest median off-gas share, 62.9 per cent, and the smallest fuel correction, 1.031 to 1.020, which is smaller than the Dutch correction at an off-gas share of 2.97 per cent. Four countries cannot carry a dose-response and these four point the wrong way.
- **D5.** The Scottish crisis-window split. Both halves are null with an MDE near 1.6; the contrast carries no information. RQ3 is answered in England and Wales alone or not at all.
- **D6.** "The crisis removed the gradient" and every phrasing in which the crisis acts on the gradient. Keep the two-window comparison, drop the agency.
- **D7.** The Scottish deprivation positive control, and with it any Scottish claim that rests on a licensed null. p 0.13 on 32 clusters is not a fired control; Scotland has no working positive control and therefore no interpretable null. Scotland stays in the replication table as an unpowered row.
- **D8.** "The French surendettement geography is income-shaped rather than poverty-shaped." Median standard of living and the 60 per cent poverty rate are near-collinear at departement grain; "poverty carries nothing once income is held fixed" is the expected output of that collinearity and needs an orthogonalisation design the paper does not have.
- **D9.** "Whatever the English within-gas gradient is measuring, it is not a portable physical fact about inefficient dwellings." An interpretation, not a claim. Also the fabric-versus-sorting distinction, which `RESULTS.md` states no open register can support. Both belong in the limitations section.
- **D10.** The 99.9977 per cent vintage audit, deleted outright per U3 and replaced by C7 and attack A7.
- **D11.** Household-level readings of any kind, and the coverage-selection bound promised in `SPEC.md` line 52 but absent from `RESULTS.md`. The bound is not dropped so much as converted: attack A1 tests the same threat directly and the paper reports A1 instead of an uncomputed bound.

### Untestable, therefore a limitation and not a claim

Ecological inference. No open register in any of the five jurisdictions carries
the joint distribution of dwelling label and household credit state. Protocol v2
section 2 calls an untestable confound an honest and publishable limitation, and
that is the status it takes here. No attack is registered for it and none is
decorative.

---

## 3. Admissibility gate for every attack below

Protocol v2 section 2 requires one control in which the claim is false. That is
insufficient, on this programme's own evidence: UK-37 found an attack whose
claim-false control returned SURVIVES, meaning it could not fail, and earlier
rounds passed non-discriminating attacks on one-sided controls. **Every attack
here carries two controls and is inadmissible until both return as registered.**

- **CONTROL-FALSE.** A construction in which the claim is false. The attack must return OVERTURNED.
- **CONTROL-TRUE.** A construction in which the claim is true. The attack must return SURVIVES.

Both run through the same code path as the real application with no parameter
changed, and both verdicts are printed beside the real verdict in the results
object. An attack that fails either control is deleted from this register by
appended amendment and its claim is dropped, not weakened.

### Shared implementation conventions

Binding on the ANALYST, so that no clarification is needed from the ADVERSARY.

1. Interpreter `05-paper-workspaces/_shared-credit-data/.venv/bin/python`. SEED=0 everywhere, `numpy.random.default_rng(0)`. No pip installs; statsmodels 0.14.6, numpy 2.4.6, pandas 3.0.3, scipy 1.18.0 are present.
2. Estimator, stated here in full so the attacks do not inherit `g2_common.py` by reference: `statsmodels.api.GLM` with `family=Poisson()`, log link, `offset=log(denominator)`, year dummies, and `fit(cov_type="cluster", cov_kwds={"groups": area_id})`. Denominators: `households` (England and Wales), `adult_pop` (Scotland), `pop21` (France), `households` (Netherlands).
3. Rung definitions. S0 = year dummies only. A1 = S0 + `offgas_share`. A2 = S0 + the country's deprivation terms (`depriv_pctile` interacted with `nation` for England and Wales, `share_dz_most_deprived_quintile` for Scotland, `income_z` and `poverty_z` for France, `income_z` and `woz_z` for the Netherlands). S3 = A1 + A2 terms. Within-gas rungs replace `share_efg` with `share_efg_gas` and restrict to areas with `n_certs_gas >= 100`.
4. The reported statistic is `exp(beta_exposure * delta)` where `delta` is whatever step equals ten percentage points in the units `share_efg` is stored in. **The ANALYST prints the observed minimum, maximum and mean of `share_efg` in each sample, states the units, and states `delta`, before any attack number is reported.** If the units differ across the four sample files, that is itself recorded as a defect and reported before proceeding.
5. Every synthetic control dataset is written to `attacks/controls/` as CSV with the same columns as the real sample, so a third party can re-run it.
6. Every attack writes one JSON object to `attacks/v2_results.json` carrying: attack id, the real statistic, the registered threshold, the real verdict, `control_false_verdict`, `control_true_verdict`, and `admissible` true only when the two control verdicts are OVERTURNED and SURVIVES respectively.
7. Adjudication is mechanical and belongs to the ADJUDICATOR, who compares the printed statistic to the printed threshold. Nothing in this register may be re-read as guidance at that step.

---

## 4. The attacks

### A1, on C1. Coverage selection.

**Confound.** Certificates exist only for dwellings that have been transacted,
rented or subsidised. The exposure `share_efg` is therefore measured on a
selected subsample whose selection rate varies by area, and areas with high
turnover or high private-rented share have both more certificates and different
distress. A null unconditional gradient is what one would see if coverage moved
the exposure and the outcome in opposite directions.

**Computation.** Build `cov = n_certs / denominator` per area-year (Netherlands:
`certificates_woning / households`). Add `log(cov)` and `log(cov)**2` to the S0
and S3 rungs in all four countries. Report the four S0 and four S3 estimates with
95 per cent cluster-robust intervals, beside the uncontrolled versions. Print
`corr(share_efg, log(cov))` per country.

**Falsification condition.** C1 is OVERTURNED if, in England and Wales or in
France, adding the coverage terms moves the S0 estimate above 1.000 by more than
0.02 in rate-ratio units, or moves its 95 per cent upper bound above 1.15. It is
WEAKENED if either country moves by more than 0.02 without crossing those
bounds. Otherwise SURVIVES.

**CONTROL-FALSE.** Generate a synthetic England and Wales outcome that depends on
coverage only and not on the label share:
`y ~ Poisson(households * exp(a + b*log(cov) + year effects))`, with `share_efg`
left at its observed values, and `b` chosen by bisection on [0, 4] so that the
S0 estimate fitted to the synthetic outcome without coverage terms equals
1.200 +/- 0.005. The claim that the S0 estimate is a property of label
composition is false by construction. The attack must return OVERTURNED, and the
coverage-controlled estimate must land within 0.02 of 1.000.

**CONTROL-TRUE.** Generate a synthetic England and Wales outcome
`y ~ Poisson(households * exp(a + log(1.20)*share_efg/delta + year effects))`
with no coverage term. The attack must return SURVIVES, and the
coverage-controlled estimate must stay within [1.15, 1.25].

**Admissibility note.** If `|corr(share_efg, log(cov))| < 0.10` in every country,
CONTROL-FALSE cannot be built as a realistic confound and the ANALYST records
that and returns to the ADVERSARY rather than improvising.

---

### A2, on C2. Is the reversal fuel-specific, or does any composition control do it?

**Confound.** Off-gas share is also a rurality, tenure, dwelling-age and
household-age index. If any strong area-level composition control flips the
English sign, then "heating fuel" is a label on an omitted rural-urban dimension
and Finding 2 is mis-attributed.

**Computation.** From `ew_epc_la_year_band_fuel.csv` build local-authority x year
shares for each of the seven fuel categories. Fit S0 plus one control, seven
times, once per fuel share, and once more with `offgas_share` itself. Record the
seven estimates. A control is said to REVERSE if the estimate rises from at or
below 1.000 at S0 to at or above 1.150.

**Falsification condition.** C2 is OVERTURNED if two or more of the six
non-off-gas single-fuel controls reverse. WEAKENED if exactly one does.
Otherwise SURVIVES.

**CONTROL-FALSE.** Build a world in which the reversal is generic. Draw a
latent area index `d` equal to the standardised `depriv_pctile`. Generate
`y ~ Poisson(households * exp(a - 0.02*share_efg/delta + 0.5*d + year effects))`.
Replace all seven fuel shares by synthetic ones, each equal to `d` rescaled to
the observed mean and variance of the corresponding real fuel share plus
independent Gaussian noise at 0.3 of that variance, SEED=0. In this world nothing
is fuel-specific and every control reverses. The attack must return OVERTURNED.

**CONTROL-TRUE.** Generate
`y ~ Poisson(households * exp(a + log(1.20)*share_efg/delta - 3.0*offgas_share_std + year effects))`
where `offgas_share_std` is the real off-gas share standardised. The reversal is
fuel-specific by construction, since only the real off-gas share enters. Keep the
seven real fuel shares as they are. The attack must return SURVIVES; if two or
more of the other six real fuel shares reverse here, the attack cannot separate
off-gas from its correlates, it is deleted and C2 is dropped.

---

### A3, on C3. Is "one of four" an effect-size statement or a cluster-count statement?

**Confound.** The count of countries with a significant conditional gradient is a
count of precisions. England and Wales has 312 clusters, France 98, the
Netherlands 286 and Scotland 32.

**Computation.** 1,000 draws, SEED=0. In each draw sample 32 local authorities
without replacement from the 312 in `sample_ew.csv`, refit the S3 rung on those
areas' area-years, and record whether the 95 per cent cluster-robust interval
lies entirely above 1. Let `pi` be the share of draws in which it does. Repeat at
98 clusters (the French count) and 286 (the Dutch count) and report all three.

**Falsification condition.** C3 is OVERTURNED if `pi` at 32 clusters is below
0.50, in which case the sentence "replicates in one of four countries" is
restated as "the three smaller legs cannot resolve a gradient of the English
size" and the count is withdrawn from the abstract. WEAKENED if `pi` at 32
clusters is in [0.50, 0.70). SURVIVES if 0.70 or above.

**CONTROL-FALSE.** Run the identical procedure on a synthetic England and Wales
panel generated with no gradient at all,
`y ~ Poisson(households * exp(a + year effects))`, `share_efg` as observed. There
is nothing anywhere to replicate, so the claim is false by construction and `pi`
must come out near 0.05. The attack must return OVERTURNED.

**CONTROL-TRUE.** Run it on a synthetic panel with a large gradient,
`RR = 1.60` per ten percentage points, generated the same way. A 32-cluster
subsample should detect that in most draws; `pi` must exceed 0.70 and the attack
must return SURVIVES.

---

### A4, on C4. Is the Scottish negative a country fact or two councils?

**Confound.** The Scottish gas-stock E-or-worse share peaks in Aberdeen City and
Aberdeenshire, high-income oil-belt areas with below-median insolvency rates.
Thirty-two clusters cannot absorb two influential ones.

**Computation.** On the Scottish within-gas plus both-confounds rung, refit
dropping each council in turn (32 fits) and each unordered pair in turn (496
fits). Report the maximum rate ratio over all 496 pair-drops, the pair that
achieves it, and the value obtained by dropping Aberdeen City and Aberdeenshire
specifically. Run the same leave-two-out sweep on England and Wales for
comparability and report its range.

**Falsification condition.** C4 is OVERTURNED if the maximum over pair-drops
reaches 1.000 or above, that is if some two of thirty-two councils are all that
stand between the two countries agreeing in sign. WEAKENED if the maximum reaches
0.900. Otherwise SURVIVES.

**CONTROL-FALSE.** Generate a Scottish outcome in which the negative lives in two
councils only: `y ~ Poisson(adult_pop * exp(a))` for the 30 councils other than
Aberdeen City and Aberdeenshire, and
`y ~ Poisson(adult_pop * exp(a - c*share_efg_gas/delta))` for those two, with `c`
chosen by bisection so the full-sample within-gas estimate equals 0.70 +/- 0.01.
The claim is false by construction and the attack must return OVERTURNED.

**CONTROL-TRUE.** Generate
`y ~ Poisson(adult_pop * exp(a + log(0.67)*share_efg_gas/delta))` uniformly
across all 32 councils. No pair-drop can lift a uniform association above 1. The
attack must return SURVIVES.

---

### A5, on C5. Court throughput, not exposure.

**Confound.** Possession claims were suspended by the 2020 to 2021 moratorium and
re-timed by the 2023 Mortgage Charter. A window contrast in a court-margin
outcome can be manufactured by throughput alone.

**Computation.** Refit the English S3 rung on three windows: pre, defined as 2015
to 2019 with 2020 and 2021 excluded outright; post-early, 2022 to 2023;
post-late, 2024 to 2025. Report all three with intervals. Also report the pre
window including 2020 and 2021 so the effect of the exclusion is visible.

**Falsification condition.** C5 is OVERTURNED if either post window returns a
point estimate above the pre-window point estimate, or a 95 per cent lower bound
above 1.10. WEAKENED if either post window's point estimate is within 0.02 of the
pre window's. Otherwise SURVIVES.

**CONTROL-FALSE.** Generate an English outcome with a genuinely steeper post
gradient: `RR = 1.10` per ten percentage points for years up to 2021 and
`RR = 1.45` from 2022, and multiply the 2020 and 2021 expected counts by 0.15 to
mimic the moratorium. The attack must return OVERTURNED.

**CONTROL-TRUE.** Generate an outcome with `RR = 1.175` in every year and the
same 0.15 moratorium multiplier on 2020 and 2021. The window contrast is null by
construction and only the moratorium is present. The attack must return SURVIVES.
If it returns OVERTURNED here, the moratorium alone manufactures the contrast,
the attack is deleted and C5 is dropped.

---

### A6, on C6. Do the MDEs survive a wild cluster bootstrap?

**Confound.** Cluster-robust asymptotics understate variance at small cluster
counts, so an analytic MDE flatters the claim that a null is informative. France
has 98 clusters over three years and Scotland 32.

**Computation.** Wild cluster bootstrap-t, Rademacher weights, 999 replications,
SEED=0, clustering on area, imposing the null on the exposure coefficient.
Compute the bootstrap standard error and the symmetric bootstrap interval per
country at the S3 rung. Recompute each MDE as
`exp(2.802 * se_boot * delta)` and print it beside the analytic MDE.

**Falsification condition.** C6 is OVERTURNED if the French bootstrap MDE exceeds
1.15, that is if the French null is not informative against a gradient the size
England and Wales reports. WEAKENED if it lies in (1.084, 1.15]. It is also
OVERTURNED if the Scottish or Dutch bootstrap MDE falls below 1.15, since C6
asserts those two are uninformative and the paper must not keep a claim in either
direction that the bootstrap contradicts.

**CONTROL-FALSE.** Build a synthetic French panel on a random 12 of the 98
departements, SEED=0, generated under the null. Precision is genuinely poor and
the claim "the French null is informative" is false by construction. The attack
must return OVERTURNED.

**CONTROL-TRUE.** Build a synthetic French panel by replicating the 98
departements four times with independent Poisson draws under the null, SEED=0,
which halves the standard error. The claim is true by construction and the attack
must return SURVIVES.

---

### A7, on C7. The Dutch construction, replacing the deleted 99.9977 audit.

**Confound.** The modal-postcode reassignment moves 8.78 per cent of certificates
and CBS suppresses WSNP counts below ten and rounds the rest to multiples of
five, so coverage falls from 266 gemeenten in 2015 to 67 in 2023 and missingness
correlates with municipality size.

**Computation.** Refit the Dutch S3 rung three ways. (i) Baseline as published.
(ii) Exposure rebuilt from `is_live_2026` prefixes only, with all defunct-code
certificates dropped rather than reassigned. (iii) Restricted to gemeenten
observed in all ten years. Report the three estimates, their intervals, and the
sample sizes.

**Falsification condition.** C7 is OVERTURNED if any variant differs from the
baseline by more than `log(1.10)` in absolute log rate ratio, or if any variant's
interval excludes 1 while the baseline's includes it, or the reverse. WEAKENED if
the largest difference lies in (`log(1.05)`, `log(1.10)`]. Otherwise SURVIVES.

**CONTROL-FALSE.** Reassign every defunct-code certificate to a live gemeente
drawn uniformly at random, SEED=0, and generate the outcome from the correctly
assigned exposure. The assignment rule now matters by construction and the attack
must return OVERTURNED.

**CONTROL-TRUE.** Set the band distribution of every defunct-code certificate to
the national band distribution, so that whichever live gemeente absorbs it, the
gemeente E-or-worse share is unchanged in expectation. The claim is true by
construction and the attack must return SURVIVES.

---

### A8, on C8. Is the Irish absence a fact about the world or about the search?

**Confound.** An absence claim is a claim about a search procedure. This one was
made by opening one file.

**Computation.** Enumerate programmatically, not by hand: (i) the complete
dataset index at data.courts.ie and every machine-readable file it lists;
(ii) the complete CSO PxStat cube catalogue via ReadCollection, and for every
cube its dimension names and its statistic labels. Flag any cube or file carrying
both a dimension matching `county|local authority|administrative area|court
office|region` and a statistic or row label matching
`arrear|possession|repossession|insolven|bankrupt|judgment|debt`. Print every hit
in full with its identifier.

**Falsification condition.** C8 is OVERTURNED if the enumeration returns one or
more object carrying both, since the audited absence would then be a search
failure. SURVIVES if it returns none. There is no WEAKENED verdict here.

**CONTROL-FALSE.** Run the identical enumeration with the concept pattern
replaced by `BER|building energy rating|income`. Two county-grain objects are
known to exist, EBA02 and CIA02, so the claim "nothing exists at county grain on
this concept" is false by construction and the attack must return OVERTURNED by
finding them. If it does not, the enumerator is broken and no absence may be
asserted.

**CONTROL-TRUE.** Run the enumeration restricted to the Central Bank of Ireland
open-data mortgage arrears resource named in `data/raw/MANIFEST.md`, which the
manifest records as national quarterly with no sub-national dimension. The attack
must return SURVIVES.

---

### A9, on C9. The least favourable cut, mechanically enumerated.

**Confound.** The published least-favourable cuts are four hand-chosen cells, one
per country, of four different kinds. See U2.

**Computation.** Enumerate the cut space by inspecting the pipeline rather than
by writing it out: read the rung dictionary and the window list from the module
objects at runtime (`inspect` on the loaded module namespace) and take the
Cartesian product of country x rung x window x gas-restriction on-or-off x
deprivation-measure variant, dropping only cells that fail the pipeline's own
minimum-cell rule. Fit every surviving cell. For each country print the minimum
rate ratio, the identity of the argmin cell, and the count of cells enumerated.

**Falsification condition.** C9 is OVERTURNED if, for any country, the enumerated
minimum is lower than the currently printed least-favourable value by more than
0.02 in rate-ratio units, or if the argmin cell is not the currently printed one.
In either case the abstract takes the enumerated minimum and names its cell.
SURVIVES only if all four match within 0.02 on both value and identity.

**CONTROL-FALSE.** Add one further cell to the enumeration whose outcome is
generated under a gradient 0.20 below the current country minimum, and place it
in a dimension the current hand list does not span, namely the
deprivation-measure variant. A correct enumerator must find it, so the attack
must return OVERTURNED. This control tests for the UK-35 truncation defect
directly: an enumerator that omits a dimension will not see the injected cell.

**CONTROL-TRUE.** Run the enumerator on a synthetic pipeline in which every cell
draws from the same generated outcome with no window, rung or measure
heterogeneity, so the true minimum equals the printed value. The attack must
return SURVIVES.

---

## 5. What happens to a claim whose attack fails a control

It is dropped, not weakened, and the drop is recorded here by appended
amendment naming the control that failed. No claim in section 2 is defended by an
attack that has not returned OVERTURNED on its CONTROL-FALSE and SURVIVES on its
CONTROL-TRUE. If C1 to C9 shrink further under that rule, the paper is smaller
and honest, and the target moves from Energy Economics to Ecological Economics on
the ladder already agreed. A paper that survives as something smaller is a
success and a paper that does not survive is a finding.

---

## 6. Amendments

None. Append below this line with date and reason.

---

## AMENDMENT 1, 2026-08-06. Second independent ADVERSARY pass.

**Reason.** A second ADVERSARY was commissioned on the same brief and found this
register already written by a first. Nothing above is altered. This amendment
records where the second pass independently agreed, three defects it found in the
register itself, and the claims and attacks it adds. Written under the same
blindness: `code/v2/`, `attacks/parts/`, `attacks/v2_results.json` and
`attacks/V2-RUN.md` were NOT opened, so nothing below is informed by any attack
outcome. Read additionally: `data/processed/` header lines and the distinct values
of the `fuel` column of `ew_epc_la_year_band_fuel.csv`, which are eight, namely
community, electricity, lpg, mains_gas, oil, other, solid_biomass, unknown, against
the seven buckets `RESULTS.md` describes. No value was read against any row key.

### A1.1 Independent agreement on the diagnosis

The second pass derived U1, U2 and U3 from `SPEC.md` and `RESULTS.md` before
opening this file and reached the same three, by the same defect classes: the
confound ladder has no falsification condition and its adverse output was promoted
to the headline, the least favourable cut is a hand written candidate list whose
claim is monotone safe, and the 99.9977 per cent vintage audit is a near identity
on the untouched population. It also independently flagged the Findings 5 and 7a
positive controls, recorded above as (a). Convergence of two blind passes is not
proof, but it is the strongest evidence available here that the three are correctly
identified.

### A1.2 Defect in A2. One of the six controls is an affine transform of the treatment control.

`offgas_share` is by construction one minus the mains gas share on known fuel
denominators, so the `mains_gas` single fuel control in A2 is the off-gas control
with the sign flipped. It will reverse whenever `offgas_share` reverses, by
identity and not by evidence. A2 as registered therefore guarantees at least one
reversal among its six non-off-gas controls, which forces WEAKENED at minimum and
puts OVERTURNED one correlated category away. This is exactly the class U3 names,
found inside the repair for U1.

**Binding amendment to A2.** Before the seven fits, the ANALYST prints the distinct
`fuel` values, the local authority by year share of each, and `corr(share_f,
offgas_share)` for each. Any category with `corr <= -0.95` or `corr >= 0.95` against
`offgas_share` is EXCLUDED from the counted set and the exclusion is printed with
its correlation. `unknown` is excluded from the counted set in any case and its
share is printed, because it is a missingness indicator and not a fuel. The
falsification condition is restated on the surviving set S: C2 is OVERTURNED if two
or more members of S reverse, WEAKENED if exactly one, otherwise SURVIVES. If
`len(S) < 3`, A2 cannot discriminate fuel from its correlates, A2 is deleted and C2
is dropped. Both controls of A2 are re-run under the restated condition.

### A1.3 Defect in A9. The reporting is repaired; the claim is still monotone safe.

A9 fixes how the minimum is found. It does not fix the sentence the minimum
supports. "No country's conditional gradient survives its least favourable cut"
remains true for any candidate space containing one null cell, and enlarging the
space can only make it truer, so no enumeration can overturn it. A9's own
falsification condition is about enumerator completeness, which is a claim about
the code, not about the world. The substantive sentence needs a statistic that can
move in both directions.

**New claim C10, replacing the substantive least favourable cut sentence.** Over
the cut space A9 enumerates, the share of cells in which the country's conditional
95 per cent interval lies entirely above one is below one half in every country.
C9 is retained unchanged as the reporting claim.

### A1.4 Defect in A8. The CONTROL-TRUE is close to tautological.

Restricting the enumeration to a resource the manifest already records as national
only cannot return a hit, so that control tests almost nothing. It is retained and
supplemented.

**Binding amendment to A8.** Before flagging, the ANALYST injects two synthetic
records into the enumerated catalogue: (i) dimensions `["County", "Year"]` with
statistic label "Average dwelling floor area", geography matching and concept not;
(ii) dimensions `["State", "Quarter"]` with statistic label "Mortgage arrears over
90 days", concept matching and geography not. The attack must flag NEITHER. If it
flags either, the conjunction is broken, A8 is deleted and C8 is dropped to a
described search rather than an asserted absence.

### A1.5 Consistency note on D7 and C4

D7 withdraws the Scottish deprivation positive control and with it any Scottish
null. C4 keeps a Scottish point claim. That is coherent and the rule is stated here
so it is not read as an inconsistency: a null requires a fired positive control to
license absence, a signed and interval-excluding estimate does not, because it
carries its own evidence of detection. C4 therefore stands on A4 alone and no
Scottish null is claimed anywhere.

---

### A10, on C3. The gradient is entirely between areas.

**Confound.** `RESULTS.md` records the exposure as the stock as lodged share over
the register's full window, time invariant within area. Year fixed effects
therefore absorb none of it and every estimate in the paper, including the one
surviving conditional gradient, is a cross sectional comparison of areas. Any area
level determinant of distress correlated with the certificate stock's composition
and not in the conditioner set is unaddressed by the whole ladder. No attack above
touches this.

**Precondition.** Build a time varying exposure for England and Wales from
`ew_epc_la_year_band_fuel.csv`: `share_efg_cum(a,t) = sum_{ly<=t, band in {E,F,G}}
n / sum_{ly<=t} n`, joined to `sample_ew.csv` on `local_authority` to `la_code`.
Print the join rate and the count of unmatched areas. Print the between area
standard deviation of the area mean of `share_efg_cum` and the mean over areas of
its within area standard deviation. If the within to between ratio is below 0.20,
the design has no within area identification, A10 is NOT IDENTIFIED, that is
recorded as the finding, and C3 carries an explicit between areas only estimand in
the abstract. This outcome is an honest limitation under protocol section 2 and is
not a failure of the attack.

**Computation.** Three Poisson QMLE fits on the England and Wales sample, all with
`offset=log(households)`, cluster robust by `la_code`, and the S3 conditioner set:
(i) `share_efg_cum` with year dummies only; (ii) `share_efg_cum` with year dummies
and local authority dummies; (iii) the published time invariant `share_efg` with
year dummies, for comparability. Report all three as `exp(beta * delta)` with 95
per cent intervals, and print `delta` and the units as clause 4 requires.

**Falsification condition.** C3 is OVERTURNED if fit (ii)'s point estimate is below
1.000, or if fit (ii)'s 95 per cent interval includes 1.000 while fit (i)'s
excludes it. WEAKENED if fit (ii)'s point estimate is more than 0.050 below fit
(i)'s in rate ratio units while its interval still excludes 1.000. Otherwise
SURVIVES.

**CONTROL-FALSE.** Generate an England and Wales outcome from a purely between area
process: `y ~ Poisson(households * exp(a + g * m_a + year effects))` where `m_a` is
the area mean of `share_efg_cum` divided by `delta` and `g` is chosen by bisection
on [0, 3] so that fit (i) on the synthetic outcome equals 1.200 +/- 0.005. The
claim that the gradient is not purely between area is false by construction and
area dummies must absorb it. The attack must return OVERTURNED and fit (ii) must
land within 0.02 of 1.000.

**CONTROL-TRUE.** Generate `y ~ Poisson(households * exp(a + g * w_at + h * m_a +
year effects))` where `w_at = (share_efg_cum - area mean) / delta`, `h` set so the
between component alone would give 1.200, and `g` chosen by bisection so that fit
(ii) equals 1.200 +/- 0.005. The within area gradient is real by construction. The
attack must return SURVIVES.

---

### A11, on C10. Robustness across the enumerated cut space.

**Confound.** A minimum over a searched space is a selected order statistic and
says nothing about the mass of the distribution. Reporting only the minimum makes
"does not survive" and "survives almost everywhere" indistinguishable.

**Computation.** Re-use A9's enumerated cells with no change to the enumerator. For
each country compute `f = (number of cells whose 95 per cent cluster robust interval
lies entirely above 1.000) / (number of cells enumerated)`. Print `f`, the two
counts, and the full cell list per country.

**Falsification condition.** C10 is OVERTURNED if `f >= 0.50` in England and Wales,
since the E&W gradient is then robust across the space and the least favourable cut
sentence is a selective summary. WEAKENED if `f` lies in [0.35, 0.50) in England and
Wales. SURVIVES if `f < 0.35` in every country.

**CONTROL-FALSE.** Re-run the enumeration on a synthetic England and Wales panel
generated with a uniform `RR = 1.40` per ten percentage points in every year and
stratum, SEED=0. Almost every cell must exclude one, `f` must exceed 0.90, and the
attack must return OVERTURNED.

**CONTROL-TRUE.** Re-run it on a synthetic England and Wales panel generated with
`RR = 1.00`, SEED=0. `f` must fall below 0.10 and the attack must return SURVIVES.
If `f` exceeds 0.35 under the null panel, the enumerated cells are not independent
enough for a share to mean anything, A11 is deleted and C10 is dropped.

---

**Scope of the re-run this amendment forces.** A2 under the restated condition,
A8 with the injected records, and the new A10 and A11. A1, A3, A4, A5, A6, A7 and
A9 are untouched and are not re-run. If A2 or A8 now fails a control, C2 or C8 is
dropped under section 5 and no further defence is attempted.
