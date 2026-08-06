# UK-15 protocol v2 run log (ANALYST)

Run 2026-08-06. Register: `attacks/ATTACK-REGISTER-V2.md`, unamended. Code:
`code/v2/`. Machine results: `results/v2_results.json` and
`results/v2_a{1..6}.json`. Shared venv, SEED = 0, B = 1,000, no pip installs,
public data already on disk. The ANALYST implemented and ran; the ADJUDICATOR
compares the numbers below against the register's conditions. No falsification
condition was altered, no window moved, no statistic substituted.

---

## 0 Machinery check, run before any attack

`code/v2/v2_validate.py`. The v2 bootstrap and the v2 Poisson fitter must
reproduce the paper as it stands, so that what is attacked is the paper and not
a reimplementation of it.

| quantity | published | v2 |
|---|---|---|
| headline C_IMD | +0.0173 (-0.0005, +0.0357), se 0.0091, MDE 0.0255 | identical to 4 dp |
| the seven standardised indices of Table 7 | -0.0190, -0.0199, -0.0236, -0.0168, +0.0157, +0.0105, +0.0318 | identical to 4 dp, same LSOA counts |

Maximum absolute discrepancy over the seven standardisations: 0.0000. The v2
Poisson uses IRLS with the categorical absorbed by weighted FWL, which makes
the 191-cell and 4,608-cell enumerations affordable; on the paper's own rows it
agrees with the pipeline's statsmodels GLM exactly.

---

## 1 Control gate, taken first

Every attack was run on both constructed worlds before it was allowed near the
real data. Worlds are built by `v2common.make_world` exactly as register
section 2.0 specifies: the real 32,844-area frame, covariates untouched, a
Poisson numerator with the expected total pinned to 69,259, coefficients solved
by bisection against a stated population statistic rather than typed in.

| attack | claim-false world | required | got | claim-true world | required | got | admissible |
|---|---|---|---|---|---|---|---|
| A1 | WORLD-D at true C=+0.0255 (achieved +0.0259) | OVERTURNED | OVERTURNED (delta_min 0.0309) | WORLD-NULL (true C=-0.0000) | SURVIVES | SURVIVES (delta_min 0.0042) | YES |
| A2 | WORLD-LODGE (true C=-0.4990) | OVERTURNED | OVERTURNED (range -1.0000 to +1.0000) | WORLD-NULL (true C=-0.0000) | SURVIVES | **OVERTURNED (range -0.0203 to +0.1881)** | **NO** |
| A3 | WORLD-PRICE (pop C_value +0.1599) | OVERTURNED | OVERTURNED (C_value* +0.1595) | WORLD-GAS (pop C_value +0.1603) | SURVIVES | SURVIVES (C_value* +0.0000) | YES |
| A4 | WORLD-PRICE (pop C_value +0.1599) | OVERTURNED | OVERTURNED (lattice_max +0.1605) | WORLD-GAS (pop C_value +0.1603) | SURVIVES | **OVERTURNED (lattice_max +0.1904)** | **NO** |
| A5 | WORLD-SIZE (pop C_value +0.1596) | OVERTURNED | OVERTURNED (C_ppsm +0.0502) | WORLD-PPSM (pop C_value +0.1600) | SURVIVES | SURVIVES (C_ppsm +0.1738) | YES |
| A6 | residual moved to the 2,693 least-deprived LSOAs | OVERTURNED | OVERTURNED (C_res +0.9243, share 0.759) | tenure permuted at SEED=0 | SURVIVES | SURVIVES (C_res +0.0262, share 0.059) | YES |

Four of six attacks are admissible. Two are not, and their claims are recorded
UNTESTED, which is not the same as true.

---

## 2 The two inadmissible attacks, and why

### A2, the full-factorial range. Claim-true control returns OVERTURNED.

WORLD-NULL has a numerator that depends on nothing but household count; its
true deprivation index is -0.0000 by construction. The register requires the
enumerated 4,608-cell range to sit inside [-0.024, +0.115] there. It does not:
the range is [-0.0203, +0.1881], escaping the upper end by 0.073. The winning
cell is the lodgement denominator, no prior standardisation on rurality and the
external rural reweighting switched on.

The cause is structural, not stochastic. Two of the four dimensions move the
index a long way on a numerator with no gradient at all. Lodgement propensity
per household is itself pro-deprived at C = -0.0884, so re-expressing a
gradient-free numerator per lodgement lands near +0.09 before anything else
happens; and reweighting to the DESNZ 48.83 per cent rural share requires a
large upweight of rural areas when the synthetic rural adoption share is only
about 18 per cent. An interval of width 0.139 cannot contain the factorial of a
null.

Robustness to an implementation choice: the four numerator variants have no
property-level meaning inside a synthetic world, so they were represented two
ways. Primary, reported above, is one constant share per variant, which is what
the register's own words require. The alternative, real per-LSOA variant
shares, gives [-0.0203, +0.2012], also OVERTURNED. The control fails either
way, so the verdict does not rest on the choice.

UNTESTED as a result: the abstract's and RESULTS.md's "ranges from -0.024 to
+0.115 across defensible specifications of the same quantity", and the
conclusion's repetition of it.

### A4, the enumerated least-favourable cut. Claim-true control returns OVERTURNED.

WORLD-GAS is built so the value gradient is wholly a gas and rurality artefact,
population C_value = +0.1603. The register requires lattice_max, the maximum of
C_value* over the 191 admissible covariate sets, to fall at or below +0.0350
there. It reaches +0.1904.

The reason is visible in the register's own rationale, which says "every
admissible set containing a gas term and rural share must remove the gradient".
That is true, and it does not gate the statistic that was registered.
lattice_max is a maximum over every non-empty subset of the pool, so it is
bounded below by the best singleton, and a singleton carrying no gas term
cannot remove a gas-driven gradient. In WORLD-GAS the three highest cells are
flat_share alone at +0.1904, flat_share with social_share at +0.1740 and
lad19cd alone at +0.1510; the gas singleton, correctly, sits at +0.0259 and
rural_share alone at +0.0732. A statistic whose value is set by the worst
member of the lattice cannot return SURVIVES on any data, which makes A4 as
registered an attack that cannot fail. The control gate caught it. This is the
same defect class the protocol was written against, appearing this time in the
register rather than in the paper.

The claim-false control passed (WORLD-PRICE, lattice_max +0.1605 on
gas_share with gasflag_share), so the failure is specifically the missing
capacity to return SURVIVES.

UNTESTED as a result: the abstract's "the least favourable cut, a
five-covariate model ... leaves +0.0318", the "between 80 and 93 per cent"
range, Table 7's completeness, and the secondary attribution conditions the
register attached to the same attack (lad19cd alone, rural_share alone), which
share A4's control gate and therefore its status.

An admissible successor would fix the statistic to the family the claim is
about, for example the maximum over covariate sets containing at least one gas
term and rural share, the family all four reported rows belong to. That is a
register amendment for the ADVERSARY, and no such number is reported here.

---

## 3 The four admissible attacks, run exactly as registered

### A1. The exclusion claim is not the power claim. OVERTURNED.

Same B = 1,000 LSOA bootstrap at SEED = 0 that produces the published interval.

| quantity | value |
|---|---|
| C_IMD | +0.0173 |
| se, MDE at 80 per cent | 0.0091, 0.0255 |
| L90 (5th percentile) | +0.0022 |
| U90 (95th percentile) | +0.0329 |
| U97.5, the smallest positive value the two-sided interval excludes | +0.0357 |
| delta_min = max(abs L90, abs U90) | **0.0329** |

Registered condition: OVERTURNED if delta_min > 0.02805. It is 0.0329.

The smallest equivalence bound these data support at the conventional two
one-sided tests level is 0.0329, not 0.0255. Every true gradient between
+0.0255 and +0.0357 lies inside the achieved confidence set, so the sentence
"a true gradient of that size or larger is excluded" is not supported by the
interval the paper itself reports. The MDE of 0.0255 is arithmetically correct
and the power reading in section 4.2 is unaffected; it is the conversion of a
power statement into an exclusion statement, at a point estimate that is 68 per
cent of the quoted MDE, that fails. Noted in passing and not part of the
condition: L90 = +0.0022 is above zero, so the "null" is one-sided significant
at 5 per cent in the positive direction.

Falls: the abstract's headline sentence, the identical sentence in section 5.1
and in the conclusion.

### A5. Wealth, or dwelling size. OVERTURNED, and this is the largest finding.

Identical 32,843-area frame, identical 69,259 adoptions, identical estimator
and bootstrap; only the ranking variable changes, from LSOA median transacted
price to median price divided by mean floor area.

| ranking variable | C | 95 per cent interval |
|---|---|---|
| median transacted price (published) | +0.1596 | +0.1377 to +0.1781 |
| median price per square metre | **-0.0051** | -0.0258 to +0.0127 |

Household-weighted rank correlation between the two rankings: 0.907.
Registered condition: OVERTURNED if C_ppsm < +0.0798. It is -0.0051.

None of the value gradient survives dividing dwelling size out of the ranking
variable. The paper's second measured number, described as "clearly positive"
and used as the organising tension of sections 1, 5.1 and 7, is a dwelling-size
gradient rather than a property-value gradient: adoption concentrates where
homes are larger, not where they are worth more per unit of floor area. The
controls establish discrimination, returning +0.0502 where the gradient is size
by construction and +0.1738 where it is price per square metre.

Falls: "Against property value the paired index is clearly positive"; the
tension that organises the introduction and section 5.1; and part of the
reading of the five-covariate standardisation, since mean_floor_area is one of
its terms and is therefore removing the thing that generates the gradient.

### A6. The tenure block Table 4 does not show. OVERTURNED.

The estimator satisfies C = (2/N) sum_i n_i (R_i - 1/2), so the aggregate is
exactly the event-weighted mean over any partition of the numerator. Verified
on the unrounded artefacts: the four blocks reconstruct +0.017305 against an
aggregate of +0.0173, an exact identity to 4 dp.

| block | properties | C_IMD | contribution to +0.0173 |
|---|---:|---:|---:|
| owner-occupied | 32,907 | +0.1235 | +0.05868 |
| social rented | 25,589 | -0.1243 | -0.04592 |
| private rented | 8,070 | -0.0117 | -0.00136 |
| **residual, not in Table 4** | **2,693** | **+0.1517 (+0.0965 to +0.2106)** | **+0.00590** |

Registered condition: OVERTURNED if the residual contributes more than 25 per
cent of the aggregate, or if its absolute index exceeds +0.1235. It contributes
34.1 per cent, and +0.1517 exceeds +0.1235. Both legs fire.

The residual block is not a mixture: all 2,693 properties carry the tenure
value "unknown". So 3.89 per cent of the numerator, dropped from Table 4
without comment, has the largest deprivation index in the decomposition and
supplies a third of the headline. The abstract's "cancellation of
owner-occupied +0.1235 against social rented -0.1243" is not a complete account
of the number it explains; those two plus private rented reproduce only +0.0114
of +0.0173. Falls: the cancellation sentence as a complete account, the section
6.2 list, and Table 4's coverage. The existence of opposed tenure components is
confirmed, not at risk.

### A3. The outcome-contaminated gas covariate. SURVIVES.

gas_share is built over all 2012 to 2026 certificates including the heat-pump
certificates that form the numerator, so every adoption depresses its own
LSOA's gas_share. Rebuilt with all heat-pump certificates removed from both
counts: 347,676 certificates with a readable main fuel removed from the
denominator and the 2,893 of them recording mains gas removed from the
numerator as well. Correlation between the published and the purged measure:
0.9961.

| specification | published | purged |
|---|---|---|
| C_value* on gas share and rural share | +0.0157 (-0.0039, +0.0350) | **+0.0226 (+0.0028, +0.0416)** |
| C_value* on the gas-flag measure and rural share | +0.0105 (-0.0086, +0.0293) | +0.0143 (-0.0050, +0.0331) |
| C_value* on the five covariates | +0.0318 (+0.0121, +0.0506) | +0.0267 (+0.0067, +0.0461) |
| C_IMD* on gas share and rural share | -0.0190 (-0.0368, +0.0005) | -0.0258 (-0.0436, -0.0062) |

Registered condition: OVERTURNED if the purged C_value* exceeds +0.0479. It is
+0.0226, below the SURVIVES threshold of +0.0319.

The contamination is real but small: the covariate is a 0.996 correlate of its
own purged version, and decontaminating it moves the two-covariate value index
by +0.0069. The registered verdict is SURVIVES. One consequence sits outside
the condition and is recorded for the ADJUDICATOR rather than claimed as a
result: on the decontaminated covariate that index acquires an interval
excluding zero, so the abstract's "neither distinguishable from zero" holds for
the gas-flag measure and no longer holds for the main-fuel measure. The
controls show the test discriminates: it leaves +0.1595 of a gradient generated
by price alone and +0.0000 of one generated by gas and rurality alone.

---

## 4 Registered as untestable, unchanged

Register section 2.7: "an area-level concentration index of heat-pump adoption
is not identified as a subsidy-incidence statistic". No open property-level
record of BUS vouchers exists, so no open computation can contradict it. It is
recorded UNTESTABLE, not tested and not supported by this run. The same status
attaches to the false-negative bound of section 5.5 and to the statement that
the numerator mixes at least four funding routes.

---

## 5 What this run establishes, for the ADJUDICATOR

Admissible: A1, A3, A5, A6. Inadmissible: A2, A4.
Verdicts on the admissible four: OVERTURNED, SURVIVES, OVERTURNED, OVERTURNED.

Claims overturned: the exclusion reading of the MDE (A1); the property-value
gradient as a statement about value rather than dwelling size (A5); the tenure
cancellation as a complete account of the null (A6).
Claim surviving: the gas standardisation is not an artefact of outcome
contamination in the covariate (A3).
Claims now untested: the -0.024 to +0.115 specification range (A2); the
"least favourable cut" label and the 80 to 93 per cent range (A4).

The measured quantities themselves are unchanged and reproduce exactly: C_IMD =
+0.0173, C_value = +0.1596, the seven standardisations, and the tenure
components. What fails is what the manuscript says those quantities mean.

The withdrawal sweep in `results/v2_results.json` lists every workspace file,
including `manuscript/UK15.docx` read as text, carrying each of 0.0255, -0.024,
+0.115, +0.0318, +0.1596, +0.1235, -0.1243, +0.0157 and +0.0105. All nine are
live in the .docx and each appears in five to thirteen files, so any withdrawal
is a repository-wide operation rather than an edit to one section.

## 6 Deviations from the register

1. A4 and A2 lattice, empty set. "Every subset of the pool" is implemented as
   every NON-EMPTY subset. The empty set is the raw index, the baseline the
   attack compares against; including it would make lattice_max equal the raw
   index on all data and turn A4 into a tautology. Recorded here because it is
   an interpretation, not a literal reading. It does not change A4's status:
   the control fails on non-empty singletons.
2. A2, D2 inside a synthetic world. The four numerator variants are defined by
   a property-level prior-certificate linkage that has no synthetic analogue.
   Implemented as one constant share per variant (register-faithful) and, as a
   robustness run, as real per-LSOA shares. Both are reported in section 2.
3. A2, D4 inside a synthetic world. The paper's rural reweighting uses the
   property-level ONSPD flag. In the real run this is exact, aggregated to LSOA
   from `bus_installs.rural_flag`. In synthetic worlds, where there are no
   properties, each LSOA's adoptions are split by its `rural_share`. The
   operation reweighted to is the paper's own target, the DESNZ 48.83 per cent
   rural share, in every world.
4. A3, WORLD-GAS is generated with exactly the functional form the
   standardisation fits, so its SURVIVES is close to guaranteed and the binding
   control for A3 is WORLD-PRICE, which fired. Stated so the gate is not read
   as stronger than it is.
5. A4 secondary attribution conditions are not reported, because they share
   A4's control gate and A4 is inadmissible. The reference rows quoted in
   section 2 are control diagnostics from WORLD-GAS, not results on real data.
6. Nothing else. No falsification condition, threshold, window or estimator was
   changed, and no control was adjusted after it was run.
