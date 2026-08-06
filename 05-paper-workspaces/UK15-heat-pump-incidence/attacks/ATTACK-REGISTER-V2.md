# UK-15 attack register, adversarial protocol v2

Written 2026-08-06 by the ADVERSARY. Append only. Amendments are appended with reasons and
never overwrite what is above.

Role boundary observed. The ADVERSARY read SPEC.md, STAGE0.md, RESULTS.md,
manuscript/MANUSCRIPT.md, manuscript/response-to-reviewers.md, data/raw/DATA-MANIFEST.md,
and the parquet SCHEMAS in data/processed (column names and row counts only, via
pyarrow.parquet.read_schema). The ADVERSARY did NOT open code/*.py or results/*.json. The
one computation run before writing this file used only numbers already printed in the
manuscript tables, and is reproduced in section 1.3 so that it can be checked.

Target journal: Energy Policy. Headline as it stands: the deprivation concentration index
is a well powered null at +0.0173 with a minimum detectable effect of 0.0255, and the
property value gradient collapses once gas grid access and rurality are controlled.

---

## 1 Task one: audit of the attacks this paper already carries

### 1.1 What was pre-specified, and what the manuscript says was pre-specified

The manuscript, section 4.5, states that the abstract carrying statistic was named before
computation and that "Two lines of attack were named at the same time and are reported in
Sections 5.2 and 5.3 whatever their outcome".

Checked against the only pre-computation artefacts in the workspace, SPEC.md (G0, 2026-07-20)
and STAGE0.md (gate run 2026-07-20, before the pipeline):

- The statistic is named in both. STAGE0.md closes with "The abstract-carrying statistic is
  the BUS-era incidence index across the property-value and deprivation distributions;
  attack it first." That is a genuine pre-specification of the estimand.
- Attack A, the lodgement composition and observability line, is pre-figured but not named
  as an attack. STAGE0.md scope note 4 records that EPC lodgement is voluntary outside
  sale, letting and grant triggers, that the false negative bound is a headline deliverable
  and that the near unity ratio must never be presented as coverage. That is the subject
  matter of section 5.2. Verdict: PARTIAL pre-specification.
- Attack B, the gas grid and rurality line, appears in neither SPEC.md nor STAGE0.md. The
  word gas appears in SPEC.md only as an off-gas covariate to be joined and as a BUS table
  to cross check, and in STAGE0.md not at all in an attack role. Verdict: NOT EVIDENCED as
  pre-specified.
- Neither document states a falsification condition, a threshold or a number for either
  attack. There is no artefact in this workspace that fixed, before computation, what
  result would have counted as the attack failing.

Finding A1 of the audit: section 4.5's sentence overstates the record. One attack line is
pre-figured by subject, one is not recorded at all, and neither carried a pre-specified
falsification condition. This is a manuscript accuracy defect, not a result defect.

### 1.2 Were the two attacks capable of contradicting the claim they tested

This is where UK-15 differs from the wave 3 nine, and the difference is real and should be
stated plainly. Both attacks returned OVERTURNED, so the question is inverted: were they
capable of returning SURVIVES on the claim they were said to test?

- Attack A test 1, denominator swap (Table 3). Three denominators, all materialised as
  columns of lsoa_analysis.parquet (households, n_uprn_distinct, n_cert_bus). The three
  intervals could have overlapped and the attack would then have reported a stable index.
  Nothing in the construction forces separation. CAPABLE OF FAILING.
- Attack A test 2, tenure composition (Table 4). The three tenure indices could have shared
  a sign and a magnitude. CAPABLE OF FAILING.
- Attack A test 3, numerator variants from the prior certificate (Table 5). The four
  variants could have agreed. Two of them do agree, which the manuscript reports as the one
  reassuring comparison in the table. CAPABLE OF FAILING.
- Attack B, gas prevalence quintiles, rural stratification and indirect standardisation
  (Tables 6, 7, A3). C_value* could have stayed near +0.1596 and the decomposition could
  have left the sign intact. CAPABLE OF FAILING.

Audit result on task one, stated plainly: the two attacks the paper carries are genuine.
None of them is an algebraic identity, none writes its verdict as literals, and each could
have returned a result that left the headline standing. On the wave 3 test, UK-15 passes
where nine of nine failed. That is a real and useful result.

### 1.3 Where the wave 3 defect class re-appears, one level down, inside the attack output

Because both attacks returned OVERTURNED, the claims that now stand in the abstract are the
attacks' own outputs, and those outputs were never themselves attacked. Four defects of the
wave 3 classes sit there.

D1, TRUNCATED CANDIDATE LATTICE (the UK-35 signature). Table 7 reports four covariate sets
and labels the five covariate row "the least favourable cut". lsoa_analysis_plus.parquet
materialises seven area covariates: gas_share, gas_share2, gasflag_share, rural_share,
flat_share, social_share, mean_floor_area, plus lad19cd. social_share and lad19cd appear in
no reported specification anywhere in the manuscript. A least favourable cut selected from
four hand written rows out of a lattice the pipeline has already built is the same defect
that survived a rebuild on UK-35.

D2, HAND ASSEMBLED RANGE. The abstract's "ranges from -0.024 to +0.115 across defensible
specifications of the same quantity" takes its lower end from one dimension (the five
covariate standardised C_IMD*, -0.0236) and its upper end from a different dimension (the
all lodgements denominator, +0.1145). The cross of the dimensions is never enumerated. The
manuscript itself says of the four numerator variants that "no principled argument selects
one of these four as the target", which makes all four admissible by the paper's own rule
and makes the unenumerated cross at least 3 x 4 x 2 x (1 + number of covariate sets) cells.

D3, A VERDICT PRODUCED BY AN ALGEBRAIC TRANSFORM OF ITS OWN INPUT (the UK-37 signature).
MDE = 2.802 x se. On the reported se of 0.0091 this returns 0.025498, which cannot be
anything else. That number is then converted, in the abstract, in section 5.1 and in the
conclusion, into "a true gradient of that size or larger is excluded". No comparison
against a confidence set is performed anywhere. An exclusion at 0.0255 is only available
when the point estimate is zero; here it is +0.0173, which is 68 per cent of the quoted
MDE. Section 4.2 states the correct power phrasing; the abstract and the conclusion do not.

D4, A DECOMPOSITION THAT IS AN IDENTITY, PRESENTED AS A FINDING, WITH PART OF IT MISSING.
For this estimator C = (2/mu) sum_i w_i y_i (R_i - 1/2) reduces to C = (2/N) sum_i n_i
(R_i - 1/2), because mu = N/H and w_i y_i = n_i/H. R_i depends only on households and is
therefore common to every numerator variant, so C over any partition of the numerator is
exactly the event weighted mean of the parts. This is verified on the manuscript's own
published numbers: Table 5 gives switchers 31,165 at -0.0108 and no prior certificate
20,755 at +0.0574, and the identity returns +0.016463 for their union against the +0.0164
Table 5 reports. The identity is therefore live in this paper.

Two consequences. First, the tenure "cancellation" cannot be evidence on its own, since any
partition sums to the aggregate by construction; it has content only against a null
partition benchmark, which is not computed anywhere. Second, and concretely, Table 4's
three tenure blocks cover 66,566 of the 69,259 adoptions. The missing 2,693 properties,
3.89 per cent of the numerator, must by the identity carry C_IMD = +0.152, which is larger
than every tenure index the paper reports, and they supply 34.2 per cent of the +0.0173
aggregate. The abstract says the null is "a cancellation of owner-occupied +0.1235 against
social rented -0.1243". Those two plus private rented reproduce only +0.0114 of the
+0.0173. A third of the headline comes from a block Table 4 does not show. This is
registered for computation as attack A6 rather than asserted here, because the exact figure
depends on unrounded inputs.

D5, minor. The four reported standardisation rows all contain rural_share and at least one
gas term. No specification isolates rurality alone, gas alone, or a pure administrative
geography control. The abstract's attribution of the collapse to "gas grid access and
rurality" jointly is therefore not separated from the possibility that either alone, or any
spatial control, does the same work. Registered as part of attack A4.

---

## 2 Task two: registered attacks

Rules binding on the ANALYST. Shared venv at
05-paper-workspaces/_shared-credit-data/.venv/bin/python, SEED = 0, no pip installs, public
data already on disk. Every attack is run exactly as written here. The falsification
condition may not be altered. Where a candidate space is specified, it is enumerated
programmatically from the schema of data/processed/lsoa_analysis_plus.parquet, read at run
time with pyarrow, never from a list typed into the script. Every attack script prints the
winning specification beside every reported extremum. The ADJUDICATOR, who wrote none of
this and ran none of it, compares each computed number against the condition below and
records SURVIVES, WEAKENED or OVERTURNED mechanically.

Positive controls are mandatory and are run before the attack is adjudicated on real data.
An attack that does not return OVERTURNED on its claim false control, or does not return
SURVIVES on its claim true control, is INADMISSIBLE, its result is discarded, and the claim
it targeted is recorded as UNTESTED, which is not the same as true.

### 2.0 Shared synthetic generator for the controls

One generator serves several attacks, so that the controls are themselves mechanical.

Take the real 32,844 row frame from lsoa_analysis_plus.parquet and keep households,
imd_rank, median_price, gas_share, gasflag_share, rural_share, flat_share, mean_floor_area
unchanged. Draw a synthetic numerator

    installs_i ~ Poisson( households_i * exp(a + x_i' b) ),  rng = numpy.random.default_rng(0)

with a solved so that the expected total is 69,259, and the coefficients in b solved by
bisection to hit a stated target statistic rather than typed in. The named worlds are

- WORLD-NULL: b = 0. True C_IMD = 0 by construction.
- WORLD-D: x = z(imd_rank), coefficient bisected so the population C_IMD equals a stated
  target to within 0.0005.
- WORLD-GAS: x = (z(gas_share), rural_share), coefficients bisected so the population
  C_value lands in [0.14, 0.18] with no price term present. The value gradient here is
  wholly a gas and rurality artefact.
- WORLD-PRICE: x = z(log median_price), coefficient bisected so the population C_value
  lands in [0.14, 0.18] with no gas or rural term present. The value gradient here is not a
  gas or rurality artefact at all.
- WORLD-SIZE: x = z(mean_floor_area), coefficient bisected so the population C_value lands
  in [0.14, 0.18]. The value gradient here is wholly a dwelling size artefact.
- WORLD-PPSM: x = z(log(median_price / mean_floor_area)), coefficient bisected so the
  population C_value lands in [0.14, 0.18]. The value gradient here is a genuine price per
  unit of floor area gradient.
- WORLD-LODGE: x = z(log(n_cert_bus / households)), coefficient bisected so that the
  households denominated and the lodgement denominated indices differ by more than 0.20.

Every world uses SEED = 0 and is regenerated inside the attack script, not cached.

---

### A1. The exclusion claim is not the power claim

CLAIM UNDER ATTACK (abstract, section 5.1, section 7): C_IMD = +0.0173 is a null with a
minimum detectable effect of 0.0255, and "a true gradient of that size or larger is
excluded, a smaller one is not".

CONFOUND: MDE is 2.802 times the standard error and is a statement about the power of a
future test. Exclusion is a statement about what the achieved confidence set rules out.
The two coincide only when the point estimate is zero. Here the estimate is +0.0173, so the
achieved interval extends well past 0.0255 on the positive side while stopping just short
of zero on the negative side, and the symmetric exclusion the abstract states is available
in neither direction at the quoted threshold.

EXACT COMPUTATION: from the same B = 1,000 LSOA bootstrap at SEED = 0 that produces the
headline interval, take the replicate distribution of C_IMD and compute the 5th and 95th
percentiles, L90 and U90. Report

    delta_min = max(|L90|, |U90|)

which is the smallest equivalence bound the data support at the conventional two one sided
tests level of 5 per cent, that is the smallest delta for which the claim |C| < delta is
supported. Also report U95, the 97.5th percentile, which is the smallest positive value the
two sided interval actually excludes. Report both against the claimed 0.0255.

FALSIFICATION CONDITION (number): OVERTURNED if delta_min > 0.02805, that is if the
smallest supportable equivalence bound exceeds the claimed 0.0255 by more than 10 per cent.
WEAKENED if 0.02601 < delta_min <= 0.02805. SURVIVES if delta_min <= 0.02601.

CONTROL, CLAIM FALSE, must return OVERTURNED: WORLD-D with the population C_IMD bisected to
+0.0255, the exact value the claim says is excluded. Run the attack unchanged. A world in
which a gradient of precisely the excluded size exists must not be certified as excluding
it.

CONTROL, CLAIM TRUE, must return SURVIVES: WORLD-NULL, true C_IMD = 0 at the same n and the
same household weights, so the achieved standard error is of the same order as the real
one. A genuine zero with this precision must return SURVIVES.

WHAT FALLS IF THIS FALLS: the abstract's headline sentence, the identical sentence in
section 5.1 and in the conclusion, and the paper's self description as a well powered null.
The MDE number itself and the power reading in section 4.2 are unaffected; only the
exclusion phrasing is at risk.

---

### A2. The specification range is hand assembled, not enumerated

CLAIM UNDER ATTACK (abstract, RESULTS.md, section 5.0): the deprivation index "ranges from
-0.024 to +0.115 across defensible specifications of the same quantity", and +0.0173 is the
headline value of that quantity.

CONFOUND: the two endpoints come from two different dimensions and their cross is never
computed. The manuscript declares every one of the four numerator variants defensible ("no
principled argument selects one of these four as the target"), declares all three
denominators defensible, reports the external rural reweighting as a legitimate variant,
and reports four standardisations. The stated range is therefore a margin of a factorial,
not the factorial.

EXACT COMPUTATION: enumerate the full factorial of the dimensions the pipeline varies,
built at run time from the artefacts rather than typed out.

    D1 denominator, from the columns of lsoa_analysis.parquet: households, n_uprn_distinct,
       n_cert_bus.  (3)
    D2 numerator, from prior_cert.parquet: all detected; observed switchers
       (prior_date present and prior_is_hp false); excluding known prior heat pump;
       no prior certificate only.  (4)
    D3 standardisation: none, plus every admissible covariate set of section A4.  (1 + L)
    D4 external rural reweighting, from bus_installs.rural_flag: off, on.  (2)

Fit and compute C_IMD for every cell of D1 x D2 x D3 x D4. Print the cell that attains the
minimum and the cell that attains the maximum, in full, beside the numbers. Report
range_min and range_max.

FALSIFICATION CONDITION (number): OVERTURNED if range_min < -0.034 or range_max > +0.125,
that is if the enumerated range escapes the stated one by more than 0.010 at either end.
WEAKENED if the escape is between 0.000 and 0.010 at either end. SURVIVES if the enumerated
range is contained in [-0.024, +0.115].

CONTROL, CLAIM FALSE, must return OVERTURNED: WORLD-LODGE, in which the numerator is
generated to depend on lodgement intensity so that the denominator dimension alone moves
the index by more than 0.20. The enumerated range must escape any interval of width 0.139
that is centred where the real one is, and the attack must fire.

CONTROL, CLAIM TRUE, must return SURVIVES: WORLD-NULL, in which the numerator depends on
nothing but household count, so every cell of the factorial returns approximately zero and
the enumerated range is comfortably inside [-0.024, +0.115].

WHAT FALLS IF THIS FALLS: the abstract's range sentence, and with it the paper's
quantitative statement of how unstable its own headline is. The direction of the finding,
that the index is unstable, is not at risk; its stated magnitude is.

---

### A3. The gas covariate is contaminated by the outcome

CLAIM UNDER ATTACK (abstract, section 5.3, section 6.1): standardising on LSOA mains gas
prevalence and rural share removes 90 to 93 per cent of C_value, leaving +0.0157
(-0.0039 to +0.0350) and +0.0105 (-0.0086 to +0.0293), neither distinguishable from zero.

CONFOUND: gas_share is defined in section 3.4 as the share of an LSOA's 2012 to 2026
certificates whose main fuel is mains gas, and it is computed over all certificates,
including the heat pump certificates that form the numerator. A dwelling with a heat pump
does not burn mains gas, so every adoption in the numerator mechanically depresses its own
LSOA's gas_share. The covariate is therefore a negative transform of part of the outcome,
and standardising on it removes part of the outcome rather than a confounder. Adoption is
17.7 times denser in the lowest gas quintile, so the contamination is concentrated exactly
where it does the most work.

EXACT COMPUTATION: build a purged gas measure at LSOA level,

    gas_share_purged = n_mainsgas_excl_hp / n_fuel_known_excl_hp

where the heat pump certificates removed from both counts are all 378,981 rows of
hp_lodgements.parquet, mapped to lsoa11cd through postcode_lookup.parquet, with any heat
pump certificate that does record mains gas as its main fuel removed from the numerator as
well as the denominator. Refit the two covariate Poisson standardisation on
(gas_share_purged, rural_share) and the five covariate one with gas_share_purged and its
square in place of gas_share, with the log household offset, and recompute C_value* and
C_IMD* with the same B = 1,000 area bootstrap at SEED = 0. Report the difference from the
published values and the correlation between gas_share and gas_share_purged.

FALSIFICATION CONDITION (number): OVERTURNED if C_value* on (gas_share_purged,
rural_share) exceeds +0.0479, that is if more than 30 per cent of the raw +0.1596 survives
a standardisation whose covariate is not contaminated by the outcome. WEAKENED if it lies
in (+0.0319, +0.0479]. SURVIVES if it is at most +0.0319, the value the paper's own least
favourable published cut reports.

CONTROL, CLAIM FALSE, must return OVERTURNED: WORLD-PRICE. The numerator is generated to
depend on log median price alone, with no gas or rural term, calibrated to a raw C_value in
[0.14, 0.18]. The contamination mechanism is present in the constructed gas_share exactly
as it is in the real one, because the synthetic adoptions are removed from the gas
denominator in the same way. Standardising on gas and rurality must leave most of the
gradient, and the attack must fire.

CONTROL, CLAIM TRUE, must return SURVIVES: WORLD-GAS. The numerator is generated to depend
on gas prevalence and rural share alone, calibrated to the same raw C_value band.
Standardisation on the purged measure must remove essentially all of it.

WHAT FALLS IF THIS FALLS: the second arm of the abstract's headline, the section 6.1
sentence "The property-value gradient in BUS-era heat-pump adoption is the gas grid, not
wealth", and contribution 2 of section 2.3. Note that the second gas measure,
gasflag_share, is not protection: it is built from the same certificates. Its contamination
is smaller but not zero, and the same purge is applied to it.

---

### A4. The least favourable cut, enumerated instead of listed

CLAIM UNDER ATTACK (abstract, section 5.3): "the least favourable cut, a five-covariate
model on gas share, its square, rural share, flat share and mean floor area, leaves
+0.0318", and "between 80 and 93 per cent of the value gradient is removed by area
covariates".

CONFOUND: four specifications are reported out of a lattice the pipeline has already
materialised. social_share and lad19cd are columns of lsoa_analysis_plus.parquet and appear
in no reported specification. A least favourable cut chosen from a hand written list is the
defect class that survived a rebuild on UK-35 and it is not admissible under protocol v2.

EXACT COMPUTATION: read the schema of lsoa_analysis_plus.parquet at run time. Form the
covariate pool programmatically as every numeric column that is not the outcome (installs),
not a denominator (households, n_uprn_distinct, n_cert_bus, n_cert_all, n_fuel_known,
n_mainsgas, n_eco_bus, n_price_txn), not a ranking variable (imd_rank, imd_decile,
median_price), not an identifier (lsoa11cd, country_code) and not a stratum label already
derived from a pool member (gas_q, rural, gas_rural). Enumerate the covariate set lattice L
as every subset of the pool subject to two mechanical rules: gas_share2 may appear only
with gas_share, and lad19cd enters as a block of local authority dummies rather than as a
scalar. Fit the Poisson with log household offset for each set in L, compute C_value* and
C_IMD*, and print the full lattice sorted by C_value*. Report

    lattice_max = max over L of C_value*

and the specification that attains it, together with three mandatory reference rows that
are added to L by rule and not by taste: rural_share alone, gas_share alone, lad19cd alone.

FALSIFICATION CONDITION, PRIMARY (number): OVERTURNED if lattice_max > +0.0479, that is if
some admissible specification retains more than 30 per cent of the raw index, which
falsifies "between 80 and 93 per cent removed" and falsifies the label "least favourable
cut" on the +0.0318 row. WEAKENED if lattice_max lies in (+0.0350, +0.0479], which leaves
the range statement standing but not the least favourable label, the tolerance of 0.0032
being the Monte Carlo spread section 6.5 concedes at B = 1,000. SURVIVES if lattice_max <=
+0.0350.

FALSIFICATION CONDITION, SECONDARY, on the attribution (number): OVERTURNED as an
attribution claim if C_value* on lad19cd alone is at most +0.0479, since a control carrying
administrative geography and no physical content would then reproduce the collapse and the
abstract's attribution to gas grid access and rurality specifically would not be
identified. Report also C_value* on rural_share alone: if it is at most +0.0479, the word
gas in that attribution is doing no measurable work beyond rurality, and the claim is
recorded as WEAKENED on attribution regardless of the primary verdict.

CONTROL, CLAIM FALSE, must return OVERTURNED: WORLD-PRICE. No admissible covariate set can
legitimately remove a gradient that is generated by price alone, so lattice_max must exceed
+0.0479 and the attack must fire.

CONTROL, CLAIM TRUE, must return SURVIVES: WORLD-GAS. Every admissible set containing a gas
term and rural share must remove the gradient, so lattice_max must fall at or below
+0.0350.

WHAT FALLS IF THIS FALLS: the abstract's "least favourable cut" label and its 80 to 93 per
cent range, Table 7's completeness, and section 2.3's contribution 1. The qualitative
finding that standardisation reduces the index is not at risk.

---

### A5. Is the value gradient wealth, or dwelling size

CLAIM UNDER ATTACK (abstract, section 5.1, section 7): "Against property value the paired
index is clearly positive, C = +0.1596 (+0.1377 to +0.1781)", and the tension between that
and the deprivation null is the organising problem of the paper.

CONFOUND: the ranking variable is the LSOA median transacted price 2019 to 2026,
unadjusted. A median transacted price is a joint function of price per unit of floor area
and of the size and type mix of what transacted. Rural and off gas areas transact larger
dwellings. If the value gradient is substantially a dwelling size gradient, then the raw
+0.1596 is not a wealth gradient in the first place, the paper's organising tension is
weaker than stated, and part of the later collapse is the mechanical removal of a size
artefact by mean_floor_area rather than the discovery of a gas grid explanation.

EXACT COMPUTATION: rank the identical 32,843 area frame on the LSOA price per square metre
proxy median_price / mean_floor_area, both already columns of lsoa_analysis_plus.parquet,
and recompute the concentration index of the identical 69,259 adoptions with household
weights, the identical estimator and the identical B = 1,000 bootstrap at SEED = 0. Call it
C_ppsm. Report it beside C_value = +0.1596, and report the household weighted correlation
between the two rankings.

FALSIFICATION CONDITION (number): OVERTURNED if C_ppsm < +0.0798, that is if less than half
the reported value gradient survives when dwelling size is divided out of the ranking
variable. WEAKENED if +0.0798 <= C_ppsm < +0.1277, that is if less than 80 per cent
survives. SURVIVES if C_ppsm >= +0.1277.

CONTROL, CLAIM FALSE, must return OVERTURNED: WORLD-SIZE, in which the numerator is
generated to depend on mean floor area alone and is calibrated to a raw C_value in
[0.14, 0.18]. C_ppsm must come out near zero and the attack must fire.

CONTROL, CLAIM TRUE, must return SURVIVES: WORLD-PPSM, in which the numerator is generated
to depend on log price per square metre alone and is calibrated to the same raw C_value
band. C_ppsm must come out at or above +0.1277.

WHAT FALLS IF THIS FALLS: the abstract's second measured number as a statement about
wealth, the "clearly positive" framing, the organising tension of sections 1 and 5.1, and
part of the interpretation of the five covariate standardisation, since mean_floor_area is
one of its terms.

---

### A6. A third of the headline comes from a tenure block Table 4 does not show

CLAIM UNDER ATTACK (abstract, section 5.2, section 6.2, section 7): "The deprivation null is
a cancellation of owner-occupied +0.1235 against social rented -0.1243".

CONFOUND: for this estimator C = (2/N) sum_i n_i (R_i - 1/2), so the aggregate index is
exactly the event weighted mean over any partition of the numerator, with no residual.
Table 4 partitions 66,566 of the 69,259 adoptions. The remaining 2,693, which is 3.89 per
cent of the numerator, are not shown, and the identity forces them to carry whatever the
other three do not. On the rounded published figures the three shown blocks reproduce only
+0.0114 of the +0.0173, leaving about a third of the headline in a block the paper does not
report and whose implied index is larger than any it does report.

EXACT COMPUTATION: on the unrounded artefacts, partition the 69,259 English adoptions by
the tenure field of bus_installs.parquet into the three reported classes plus a residual
class holding every row not in them, print the residual class's row count, its tenure field
values and their frequencies, and compute its C_IMD on the identical frame and estimator
with the same bootstrap. Verify the identity by checking that sum over blocks of
(N_g / N) * C_g reproduces the aggregate +0.0173 to four decimal places, and report the
share of the aggregate contributed by the residual block.

FALSIFICATION CONDITION (number): OVERTURNED if the residual block contributes more than
25 per cent of the aggregate index, or if |C_IMD| of the residual block exceeds +0.1235,
the largest component the abstract names. WEAKENED if the contribution is between 10 and
25 per cent. SURVIVES if it is below 10 per cent. If the identity check fails to reproduce
the aggregate to four decimal places, the attack returns OVERTURNED regardless, because the
decomposition would then not be the decomposition of the reported number.

CONTROL, CLAIM FALSE, must return OVERTURNED: reassign the 2,693 residual properties to the
2,693 least deprived LSOAs, keeping the other three blocks untouched. The residual block's
index then approaches its upper bound and its contribution exceeds 25 per cent, so the
attack must fire.

CONTROL, CLAIM TRUE, must return SURVIVES: permute the tenure labels at random across the
69,259 adoptions at SEED = 0, preserving the four block sizes. Every block then has the same
expected index and the residual block contributes about 3.89 per cent, well under 10, so
the attack must return SURVIVES.

WHAT FALLS IF THIS FALLS: the abstract's cancellation sentence as a complete account, the
section 6.2 list of what sits behind the zero, and Table 4's coverage. The existence of
opposed tenure components is not at risk.

---

### 2.7 Registered as UNTESTABLE

CLAIM: "an area-level concentration index of heat-pump adoption is not identified as a
subsidy-incidence statistic" (title, abstract, contribution 1, section 6.1, conclusion).

Falsifying this would require showing that the measured numerator is the BUS funded
population, or bounding the difference between them. No open property level record of BUS
vouchers exists; the manuscript states this and the data manifest confirms that MCS
microdata is not open. Every computation available on open data can vary the numerator, the
denominator and the covariates, and can therefore only ever demonstrate instability, which
is the direction the claim already asserts. There is no open computation whose result could
contradict it.

It is therefore recorded as UNTESTABLE on open data rather than given a decorative attack.
The honest reading is that the paper's central claim is an identification argument supported
by demonstrated instability, not a measured quantity with a falsification condition, and the
manuscript should not be read as having tested it. Note that the same status attaches to the
false negative bound of section 5.5, which is a floor derived from an unobservable, and to
the statement that the numerator mixes at least four funding routes, which is established by
construction from the transaction type field rather than tested.

---

## 3 Adjudication

The ADJUDICATOR records, for each of A1 to A6: the two control outcomes first, then
ADMISSIBLE or INADMISSIBLE, then only for admissible attacks the verdict SURVIVES,
WEAKENED or OVERTURNED against the numbers above. No judgement about whether a finding is
really fine is admissible at that step.

Withdrawal, if any claim is withdrawn, is a repository wide operation: a script greps the
whole UK15 workspace, including manuscript/UK15.docx converted to text, for the distinctive
numbers of the withdrawn claim (0.0255, -0.024, +0.115, +0.0318, +0.1596, +0.1235, -0.1243)
and reports every surviving instance. Wave 3 produced at least three claims recorded as
withdrawn that survived verbatim in sections a rebuild had not edited.

## 4 Amendments

None. Append below this line with date, reason and author role.
