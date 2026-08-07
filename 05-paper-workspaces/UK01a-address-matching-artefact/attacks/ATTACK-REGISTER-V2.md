# UK-1a attack register, adversarial protocol v2

Written 2026-08-06 by the ADVERSARY. Append only. Later amendments are appended with
reasons and are never overwritten.

Role separation. I did not write the SPEC, the analysis code or the results. I read
`RESULTS.md`, `README.md`, `BLOCKERS.md`, `data/raw/MANIFEST.md`,
`manuscript/MANUSCRIPT.md`, `manuscript/UK01a.docx`, `manuscript/response-to-reviewers.md`,
the three files in `manuscript/red-team/`, `references/VERIFICATION-REPORT.md`,
`ADJUDICATIONS.md` section A13, and `_shared-infrastructure/docs/INFRASTRUCTURE.md`
sections 3 and 4 with `docs/linkage_run.log`. I did not open `code/*.py` or
`data/processed/*.json`. Nothing forbidden was opened.

House rules for the ANALYST who runs these: Python only, shared venv
`_shared-credit-data/.venv/bin/python`, `SEED=0`, no pip installs, no network,
real computed numbers only. Every candidate space below is enumerated in code from
the dimensions the pipeline already varies. Hand written candidate lists are
inadmissible and any attack executed against one is void. Intermediates above 50 MB
are written outside `results/`.

---

## 0. The claims under test

| id | claim | where it lives |
|---|---|---|
| C1 | The naive address join inverts the efficiency to insolvency gradient and the concentration filter restores it, that is, the two gradients differ | Abstract sentences 3 and 4; section 1 paragraph 2; section 7.4; conclusion |
| C2 | Restricting to addresses hosting at most five companies restores a **monotone** gradient | Abstract sentence 4; section 7.3 (qualified there to A through F endpoints) |
| C3 | The inversion is produced by insolvency practitioners' mid-sized offices through reverse causality, not by mega-agents | Abstract sentences 6 and 7; section 6; conclusion |
| C4 | The naive model's significance is an artefact of unclustered errors, it collapses under address clustering while the filtered model survives, and an address-clustered error is a sufficient diagnostic | Abstract sentence 8; section 7.3, 7.4; Box 1 item 4; contribution 3 |
| C5 | Filtered band F odds ratio 2.034, premises-clustered 95 per cent interval 1.380 to 2.999; band A 0.466, 0.271 to 0.799 | Table 9; abstract by implication; conclusion |
| C6 | The threshold is evidence based and not a knife edge: the gradient is stable for any N at most 5 | Section 5.5, section 7.5 |
| C7 | Register attrition is non-random, its direction is knowable, and the surviving gradient is therefore attenuated so M1 is conservative in sign | Section 8.1; RESULTS section 3.2 |
| C8 | The association does not steepen with sectoral energy intensity, which points away from an energy operating cost channel | Section 7.6; conclusion |

C3 carries a sub-claim that no computation in this workspace can reach and that is
recorded here rather than attacked: **the temporal order**. "Address concentration is
partly an outcome" asserts that the registered office changed after the insolvency.
The register is a single snapshot at 2026-07-01, no dissolution date, no address
history, and monthly capture began in July 2026. The migration rule is an institutional
citation ([45], [46]), not a measurement in this data. If A3 and A4 both survive, the
paper may say the channel accounts for the inversion and that the institution is
documented in law and guidance; it may not say the direction was measured here.

---

## 1. TASK ONE. Audit of the attacks this paper actually passed

**Finding: there was no attack register. No attack on this paper was ever capable of
contradicting a claim, because no attack was ever registered.** `attacks/` did not
exist before this file. There is no falsification condition, no threshold, and no
positive control anywhere in the workspace. `PAPER-PROTOCOL.md` gate G2 required the
audit to "name the single statistic that carries the abstract and attack that first,
against at least the two most obvious confounds"; no artefact of that step survives for
UK-1a. What exists instead is (a) three referee reports written after the results were
visible, and (b) internal diagnostics the paper reports as results. Judged as attacks:

| device | could it have contradicted its claim? | signature |
|---|---|---|
| M4x1, dropping "the three largest band-A IP offices" flips band A from 2.62 to 0.52 | **No.** The three addresses are selected as the largest band-A addresses whose residents are already insolvent, that is, selected to maximise the movement they are then reported to produce. There is no derived comparison, for example the movement from dropping the three highest leverage addresses of any type, or the distribution of the movement over all size-matched triples | hand-written candidate list |
| M4x2, dropping all 2,767 IP-signature addresses | **No.** The screen is defined on the outcome. It removes 8,123 of 10,955 events, 74.1 per cent, by construction. Any outcome-defined screen of that size moves every band coefficient. The comparison that would discriminate, an event-count-matched screen defined on something other than the outcome, was never run | control world that does not embody the truth of the claim |
| "74.1 per cent of unfiltered events sit at IP-signature addresses" | **No.** The screen keeps addresses where at least half the residents are in insolvency. Events concentrating there is close to definitional | algebraic near-identity |
| The IP-signature screen thresholds, at least 3 companies and at least 50 per cent insolvent | **No.** Both numbers are chosen, neither is derived from the screen's own null, and no sweep over either is reported | control threshold chosen rather than derived from its own null |
| "The A/B tilt is 3.4 pp, far too weak to reverse a sign" | **No.** No computation of the tilt that would be needed to reverse the sign is offered, so the test cannot return "large enough" | verdict asserted, not computed |
| Threshold path, N in {1, 2, 3, 5, 10, 25, 50, 100, no filter} | **Partly.** It is a real sensitivity and it did change the paper, but the grid has no point between 5 and 10, which is exactly where band A moves from 0.466 at p = 0.006 to 0.746 at p = 0.383. The claim "stable for any N at most 5" is evaluated at four points and N = 4 was never run | candidate grid with no point between its own decision boundaries |
| M1x, the filtered model minus IP-signature firms | **Partly capable, and it did bite**: band D fell to 1.098 and lost significance. It shares M4x2's outcome-defined screen, so its endpoint result is not clean either |  |
| M6 band by intensity interactions, read as "points away from an energy cost channel" | **No.** A null on 1,332 events across six interaction terms with no minimum detectable effect reported. The programme's own standard, UK-36, requires a control that fires before a null is read as absence | null read as absence with no positive control |
| Premises-clustered standard errors | **This is the one device that did contradict a claim**, and it came from referee 1, not from the pipeline. It killed M4's headline. But it was then absorbed as the paper's own third contribution and **was never itself attacked**. The filtered model's survival under clustering is asserted at the one clustering level at which it cannot fail, because the filter guarantees about 1.5 firms per premises. See A6 |  |

Plainly: the referee read was substantive and it changed the paper, which is more than
batch A found for its five red-teamed papers. It is still not verification. Every
diagnostic the revision then built to support the corrected mechanism is
outcome-defined, hand-selected, or both, and the diagnostic that did the damage was
promoted to a contribution without ever being tested at a level where it could fail.

**Two documentation defects found by reading, before any attack runs.**

1. The withdrawal of the Rev 1 story was not repository wide, which protocol v2 requires.
   `README.md` still carries, as current: M4 band A 2.62 and M1 band A 0.53 with
   "p < 1e-77"; "n = 148,594 estimated", the listwise-deletion sample the revision
   withdrew as selection on the outcome; and "Attenuation is monotone in the
   concentration threshold and stable at N at most 5", the sentence referee 1 showed to
   be literally false and the revision replaced. A reader of the repository is told the
   withdrawn version.
2. The abstract asserts that the naive join produces "a precisely estimated and
   wrong-signed effect" and, five sentences later, that the naive model's significance
   is an artefact. The visual abstract caption says the inversion "is not
   distinguishable from noise once within-address clustering is respected". Under the
   paper's own stated inference no M4 band term is distinguishable from the null. The
   first sentence of the abstract is true only of the iid column the paper declares
   wrong. This is not a rounding slip, it is the batch A UK-16 pattern: the abstract
   states a stronger object than the results section supports. A1 is the test that
   decides what the abstract may say.

---

## 2. TASK TWO. What is inherited, and what a defect there would do

UK-1a inherits less shared code than batch A section 3 predicted, and the exception
matters in the opposite direction from the usual one.

| inherited object | built by | what UK-1a takes | consequence of a defect |
|---|---|---|---|
| `BasicCompanyDataAsOneFile-2026-07-01.zip` | shared download | the raw zip only. Per `data/raw/MANIFEST.md`, UK-1a **re-reads the raw CSV** because the shared parquet keeps only `RegAddress.AddressLine1`; the address key, the normalisation and the concentration measure are local to `code/02_match.py` | The paper's central measurement is **not** shared, so a shared address defect cannot reach C1 to C6. The converse is the finding: the shared `companies_basic.parquet` that UK-02, UK-07, UK-08 and UK-11 use carries a **coarser address key than the one this paper says is required**, and none of them can have applied this paper's screen. Any cross-paper claim that the sister papers are protected by UK-1a's rule is false as things stand |
| `gazette_events_sample.parquet`, `gazette_events_linked.parquet` | `gazette_pull.py`, `link_gazette_companies.py` | all of section 8.1, the link rates 79.51, 46.42, 31.52, 28.07, and the outcomes of M2 and M3 | C7 rests entirely on this. The shared doc states in its own words that the match rate "confounds extraction quality with register attrition"; the manuscript reads the same numbers as attrition alone. A7 tests this |
| CVL resolution extraction at 13.08 per cent | shared pull; the feed truncates that notice type before the company number | the 55,716 denominator and the "all types" row | The 65.57 per cent overall extraction rate is dominated by one truncated notice type. Any statement built on the pooled row inherits a known collection artefact |
| `energy_intensity_section.csv`, 20 SIC sections | UK-08 `code/02_clean.py` | M5 and M6, hence C8 | A mapping defect in 20 rows propagates to the only evidence the paper offers against an energy cost reading of its own headline |
| EPC register, ONS accounts | local, read in place | C5's regressor | Local, not inherited |

Second channel, and it is the one batch A would have missed here. The premises key is
hybrid, `U:uprn` where a UPRN exists and `A:postcode|address` otherwise, and UPRN
coverage is vintage dependent, 90.31 per cent overall and back-filled for older
lodgements. So the clustering unit, the deduplication unit and the match unit are all
functions of certificate vintage. Referee 2 asked for this to be quantified and it was
not. A5 and A6 both intersect it.

---

## 3. TASK THREE. Registered attacks

Adjudication is mechanical. The ADJUDICATOR reads the computed number against the
condition. Every attack carries two positive controls; failing either makes the attack
inadmissible and its claim **untested**, which is not the same as true.

### A1. The abstract's claim is never tested as a difference (C1)

**Confound.** M1 and M4 are two separately estimated models on nested samples, compared
by eye. Under the paper's own preferred inference not one M4 band term is
distinguishable from the null: band A p = 0.092, band F p = 0.154. "The join inverts
the gradient" may therefore be a wrong-signed point estimate inside a confidence region
that contains the filtered gradient.

**Computation.** Pool all 485,112 T1 matched firms. Define `S_i = 1[c(a_i) > 5]` from
the same concentration object the filter uses. Fit the M1 specification with band, `S`,
and band by `S` interactions, plus every M1 control (SIC section with the administrative
and missing levels, log floor area, age, postcode area), errors clustered on the
registered address key. Report the joint clustered Wald test of the six band by `S`
interactions and the per-band interaction odds ratios with clustered intervals.

**Candidate space.** The band levels are enumerated from the fitted design matrix after
the pipeline's own pooling rule, not written out. The clustering key is the registered
address key the filter is computed on.

**Falsification condition.** OVERTURNED if the joint clustered Wald p > 0.05.
WEAKENED if the joint p < 0.05 but the band F by `S` interaction interval covers 1.0 or
the band A by `S` interval covers 1.0. SURVIVES if the joint p < 0.01 and both the band
A and the band F interaction intervals exclude 1.0.

**Control FALSE.** Permute `S` across firms with its marginal held fixed, SEED=0, 20
draws. The attack must return OVERTURNED, joint p > 0.05, on at least 19 of 20.

**Control TRUE.** Keep the pooled sample and covariates. For `S = 1` firms only,
redraw the outcome from a logit whose band coefficients are the M1 coefficients with
band A multiplied by 4 in odds and band F divided by 3, keeping the event rate at
2.258 per cent. The attack must return SURVIVES, joint p < 0.001.

### A2. "Restores a monotone gradient" is a point-estimate statement (C2)

**Confound.** Monotonicity is read off six point estimates. Band B at 0.906 with
p = 0.319 and band D at 1.213 with p = 0.020 are adjacent to a reference of exactly
1.000, and the paper's own M1x diagnostic sends band D to 1.098 with p = 0.25. The
abstract carries "monotone" unqualified while section 7.3 qualifies it to the endpoints.

**Computation.** From M1's clustered coefficient vector and clustered covariance, draw
10,000 multivariate normal replicates, SEED=0, and report the share in which
`b_A < b_B < 0 < b_D < b_E < b_F` holds. Repeat on M1x and on the strict-outcome
variant M1s. Report separately the number of the five adjacent contrasts,
A to B, B to C, C to D, D to E, E to F, whose clustered interval excludes zero.

**Candidate space.** The band order is the register's own A to G scale after the
pipeline's A+ pooling, taken from the fitted design matrix.

**Falsification condition.** OVERTURNED if the monotone probability in M1 is below 0.50,
or if fewer than 2 of the 5 adjacent contrasts are individually significant at 0.05.
WEAKENED if the probability is 0.50 to 0.80. SURVIVES if the probability is at least
0.80 and at least 3 adjacent contrasts are significant. In the OVERTURNED and WEAKENED
cases the abstract must say endpoints, as section 7.3 already does.

**Control FALSE.** Shuffle the band label within postcode area, SEED=0, refit, and run
the procedure. It must return a monotone probability below 0.05.

**Control TRUE.** Simulate outcomes on the real covariates from a logit with band odds
ratios 0.30, 0.55, 1.00, 1.45, 2.00, 3.00 for A, B, C, D, E, F and the observed event
rate. The procedure must return a monotone probability of at least 0.80.

### A3. The mechanism rests on an outcome-defined screen (C3)

**Confound.** The IP-signature screen flags addresses by the insolvency status of their
residents, so removing them removes 74.1 per cent of events by construction. The
non-circular version, referee 1's leave-self-out screen, is named in section 7.6 as
"the natural refinement" and was never run.

**Computation.** Three arms.
(i) Leave-self-out screen. For firm i at address a, count the companies at a other than
i in an open insolvency status. Flag i if that count is at least k and its share of the
other residents is at least 0.5, requiring at least 3 residents. Sweep k over every
integer from 1 to the maximum observed other-insolvent count, enumerated from the data.
(ii) Refit M4 excluding flagged firms at every k, clustered on address, and report band
A, band F and the number of firms and events removed.
(iii) Event-count-matched placebo. For each k, remove the same number of firms and the
same number of events drawn from unflagged addresses, matched on companies-per-address
decile and EPC band, SEED=0, 20 draws, and refit. Report the placebo distribution of
band A.

**Candidate space.** k is swept over the full integer range the data contains. Matching
strata are the deciles of the concentration variable the pipeline already computes and
the band levels of the fitted design.

**Falsification condition.** OVERTURNED if at every k in the sweep the leave-self-out
M4 band A remains above 1.50, that is, the inversion survives removal of the
practitioner channel; also OVERTURNED if at the k that removes the fewest firms the
observed band A movement lies inside the central 90 per cent of the placebo
distribution, that is, an event-matched removal of anything does the same work.
WEAKENED if band A falls below 1.50 but stays above 1.00 at every k.
SURVIVES if at some k the band A falls below 1.00 and lies outside the placebo interval.

**Control FALSE.** Replace the screen by a random address flag with the same
size distribution, SEED=0. The attack must return OVERTURNED.

**Control TRUE.** Synthetic register: take the primary sample, choose 200 addresses at
random, SEED=0, and migrate to them the registered address of firms drawn to be events,
so that the migration channel exists by construction at a known magnitude. The
leave-self-out screen must recover at least 80 per cent of those addresses and its
removal must return band A below 1.00.

### A4. Are the flagged addresses insolvency practitioners at all? (C3, the label)

**Confound.** "Insolvency practitioners' offices" is an institutional label attached to
a purely statistical screen. Addresses that host a struck-off cohort of one agent's
shells, or one group's subsidiary cluster, satisfy the same screen. The whole reverse
causality narrative depends on the label being right.

**Computation.** Token lift. Tokenise `CompanyName` for every company at the 2,767
flagged addresses and for a control pool drawn from unflagged addresses matched on the
companies-per-address decile, SEED=0. Compute each token's log lift with a Laplace
prior and report the top 30 tokens by lift with raw counts, plus the share of flagged
addresses hosting at least one company carrying any of the top 30.

**Candidate space.** Tokens are enumerated from the register's own name field. No
vocabulary is written by hand at any point; whether a token denotes insolvency practice
is adjudicated after the list is printed.

**Falsification condition.** OVERTURNED if no token in the top 30 by lift denotes
insolvency, liquidation, receivership, recovery or restructuring practice.
WEAKENED if 1 to 4 do. SURVIVES if at least 5 do and at least half the flagged
addresses host a company carrying one.

**Control FALSE.** Run the identical procedure on a random size-matched address set. It
must return no such token in its top 30.

**Control TRUE.** Run the identical procedure on the six largest hosting addresses,
which are documented formation-agent premises. It must recover formation-agent
vocabulary in its top 30, which shows the instrument can find a known institutional
signature, and it must not return insolvency-practice vocabulary.

### A5. The headline estimate is uncontrolled for certificate vintage (C5)

**Confound.** Band is the latest certificate anywhere in 2012 to 2026. The modelling
methodology moved under successive Part L revisions; the F and G share of letting
certificates fell from 10.41 per cent in 2017 to 0.58 per cent in 2023, so a matched
band F premises is disproportionately one with an old or non-letting certificate; and
UPRN coverage is vintage dependent, so address-keyed premises skew old. Referee 2
required a lodgement-year control and a 2019 onward cut. The revision declined to
compute either and recorded the decline.

**Computation.** Refit M1, premises-clustered, in three variants:
(a) lodgement-year fixed effects, years enumerated from the data;
(b) restricted to premises whose latest certificate was lodged in 2019 or later;
(c) transaction-type fixed effects, levels enumerated from the register field.
Report band A and band F odds ratios, clustered intervals and p in all three, plus the
joint test of band by lodgement-decade interactions.

**Candidate space.** Years and transaction types are enumerated from the parsed EPC
columns named in `data/raw/MANIFEST.md`. No bins are chosen by hand.

**Falsification condition.** OVERTURNED if band F's clustered interval covers 1.0 in
any of (a), (b), (c). WEAKENED if band F's point estimate falls below 1.380, the lower
bound of the reported interval, in any of them, or if the band by decade joint test
returns p < 0.01. SURVIVES if band F stays above 1.380 with clustered p < 0.05 in all
three.

**Control FALSE.** Replace the band by a synthetic band that is a deterministic
function of lodgement year alone, so any band to outcome association is pure vintage.
The attack must return OVERTURNED.

**Control TRUE.** Simulate outcomes from a band effect drawn independently of lodgement
year, with lodgement year balanced across bands by construction and the observed event
rate. The attack must return SURVIVES.

### A6. The clustering that killed M4 was never applied at a level where M1 could fail (C4, C5)

**Confound.** This is the attack the brief demands and the paper's own construction
forecloses. M1's clusters are premises keys with 1.48 firms each, so premises
clustering is arithmetically close to iid and cannot bite. The paper documents that one
building appears under several normalised strings, Shelton Street at 75,522 and 11,849,
and states in section 5.3 that its filter is anti-conservative for exactly that reason
and that postcode-and-primary-number filtering is the robustness variant that would
close the gap. That variant was never run. If dependence lives at the building or the
postcode, M1's inference is as unprotected as M4's was under iid, and contribution 3,
that an address-clustered error is a sufficient diagnostic, fails on its own terms.

**Computation.** Two arms.
(i) Clustering ladder. Enumerate every address coarsening the pipeline's own parsed
columns support, from the finest to the coarsest, and refit M1's covariance at each:
premises key, normalised address string, postcode plus primary street number, full
postcode, postcode sector, postcode district, postcode area, local authority. Report
band A and band F odds ratios, clustered p, cluster count and maximum cluster size at
every level.
(ii) Refilter. Recompute concentration at postcode plus primary street number, reselect
the primary sample at the same threshold of 5, refit M1, report n, events, band A and
band F with clustered intervals.

**Candidate space.** The ladder is enumerated from the address components the parser
already produces, listed in the manifest as postcode, address1 to address3, street
number, unit number, floor, local authority. Nothing is added by hand. Levels with
fewer than 50 clusters are reported but excluded from adjudication.

**Falsification condition.** OVERTURNED if band F's clustered p exceeds 0.05 at any
ladder level with at least 50 clusters, or if the refiltered M1 band F point estimate
falls below 1.380. WEAKENED if band F's clustered p exceeds 0.01 at any such level, or
if the refiltered sample loses more than 20 per cent of its firms and band F moves
outside 1.380 to 2.999. SURVIVES if band F holds p < 0.01 at every level with at least
50 clusters and the refiltered band F stays inside its reported interval.

**Control FALSE.** Build a primary-sample replica in which band is assigned at the
building level and the outcome carries a building random effect of variance chosen so
that the design effect at building level is at least 3, with no true band effect. The
procedure must return band F significant under premises clustering and not significant
under building clustering, that is, it must detect that premises clustering is
insufficient.

**Control TRUE.** Build a replica with a real band effect and no building random
effect, outcomes independent given covariates. The procedure must return band F
significant at every ladder level.

### A7. The attrition evidence is inherited and its own builder disclaims it (C7)

**Confound.** Section 8.1 reads link rates of 79.51 against 31.52 per cent as proof
that register attrition is non-random. `_shared-infrastructure/docs/INFRASTRUCTURE.md`
section 4 states that the same rate "confounds extraction quality with register
attrition". One notice type extracts a company number from 13.08 per cent of notices
because the feed truncates it. Link rate given number is a function of attrition,
number formatting and extraction quality together.

**Computation.** From `gazette_events_linked.parquet`, take every notice with an
extracted number that did not link. Classify each number as well formed or malformed
against the register's own format rules, with the valid prefix set and length
enumerated from the observed company numbers in the snapshot rather than asserted.
Report the malformed share overall and by event type, and the linked share among the
well-formed remainder by event type.

**Candidate space.** Prefixes and lengths are derived from the register's own number
column. No prefix list is written by hand.

**Falsification condition.** OVERTURNED if the malformed share among extracted but
unlinked numbers exceeds 20 per cent overall, or if it differs by more than 10
percentage points across the four event types; in either case the differential is
confounded and section 8.1's quantification must be restated as an upper bound on
attrition. WEAKENED if the well-formed-only link rate differential between winding-up
and CVL narrows by more than 10 percentage points relative to the reported 79.51
against 31.52. SURVIVES if the malformed share is below 5 per cent in every event type
and the differential narrows by less than 5 percentage points.

**Control FALSE.** Corrupt 30 per cent of one event type's numbers by dropping a digit,
SEED=0. The classifier must flag them and the attack must return OVERTURNED.

**Control TRUE.** Draw 20,000 company numbers at random from the register itself,
SEED=0, and pass them through the classifier. It must return a malformed share below
1 per cent.

### A8. The energy-intensity null is read as absence with no power calculation (C8)

**Confound.** Six band by intensity interactions on 1,332 events, with intensity a
20-level section variable, are declared to point away from an energy cost channel. No
minimum detectable effect is reported anywhere.

**Computation.** For the M6 design as fitted, compute by simulation, SEED=0, 2,000
replicates, the minimum detectable band F by intensity interaction odds ratio at 80 per
cent power and a two-sided 0.05 level, holding the design, the event rate and the
clustering fixed. Report the same for band E.

**Candidate space.** The interaction terms are enumerated from the fitted design matrix.

**Falsification condition.** OVERTURNED if the minimum detectable interaction odds ratio
exceeds 2.00, that is, the design cannot detect a doubling of the gradient slope, in
which case the null is uninformative and the "points away from an energy cost channel"
sentence must be withdrawn from section 7.6 and the conclusion. WEAKENED if it lies
between 1.50 and 2.00. SURVIVES if it is below 1.50.

**Control FALSE.** Refit the power computation on a design with one tenth of the events.
It must return a larger minimum detectable effect and OVERTURNED.

**Control TRUE.** Inject a true band F by intensity interaction at the computed minimum
detectable value into simulated outcomes and confirm the fitted model recovers it at
p < 0.05 in at least 75 per cent of 200 replicates, which shows the power computation
is calibrated to the estimator actually used.

### A9. "Stable for any N at most 5" is evaluated on a grid with a hole in it (C6)

**Confound.** The reported grid is 1, 2, 3, 5, 10, 25, 50, 100 and no filter. N = 4 was
never run, and the collapse of band A from p = 0.006 at N = 5 to p = 0.383 at N = 10
happens inside an interval containing four unevaluated integers. A knife edge at N = 6
is consistent with everything reported.

**Computation.** Refit the M1 specification at every integer N from 1 to 100, clustered
on the address key, and at the concentration values the data actually contains above
100 up to the no-filter case, enumerated from the concentration distribution. Report
band A and band F odds ratios and clustered p at every N, print the winning and losing
N beside every claim, and report the least favourable N inside the claimed-stable
region N at most 5.

**Candidate space.** The grid is the full integer range to 100 plus the realised
concentration values above it, enumerated from the concentration object. No grid is
written by hand.

**Falsification condition.** OVERTURNED if at any integer N at most 5 band A's clustered
p exceeds 0.05, or band F's point estimate falls below 1.380. WEAKENED if band A's
clustered p first exceeds 0.05 at N = 6 or N = 7, which makes the threshold a knife
edge and requires section 7.5 to say so. SURVIVES if band A holds p < 0.05 for every
N at most 5 and the first loss of significance occurs at N of at least 8.

**Control FALSE.** Run the same sweep on a sample in which the band is shuffled within
postcode area, SEED=0. It must return OVERTURNED at every N.

**Control TRUE.** Run the same sweep on simulated outcomes with a real band effect
independent of concentration. It must return SURVIVES, with no N at most 5 losing
significance.

---

## 4. Order of execution

A1 and A2 first: they decide what the abstract may say. Then A6, which decides whether
the paper's third contribution stands. Then A5 and A9 on the headline estimate and its
threshold. Then A3 and A4 on the mechanism. A7 and A8 last, both cheap, both attached
to sentences rather than to tables.

An attack whose two controls do not both return as specified is inadmissible and its
claim is recorded UNTESTED, not SURVIVES.

---

## 5. Amendments

Appended after the fact, with reasons, never overwriting the text above.

### Amendment 1, 2026-08-07. A3's second OVERTURNED trigger.

**Raised by.** The ADJUDICATOR, `attacks/V2-ADJUDICATION.md` section 6, on independent
recomputation. Recorded by the REPAIRER.

**The defect.** A3's second OVERTURNED trigger reads: "also OVERTURNED if at the k that
removes the fewest firms the observed band A movement lies inside the central 90 per cent
of the placebo distribution". In this data the k that removes the fewest firms is
k = 647, which removes **one firm and no events**. Its placebo also removes one firm. The
twenty placebo draws run 2.517589 to 2.5176005 and the observed band A is 2.51766, outside
the central 90 per cent by six parts in a hundred thousand. The trigger did not fire, so the
recorded SURVIVES verdict stands unchanged. But at that k neither arm of the comparison does
any work, and the trigger was decided on the fifth decimal place of an odds ratio. As
written it is a coin toss on numerical noise, in either direction.

**Amendment.** The second OVERTURNED trigger is evaluated at **the k that minimises band A**
(here k = 6, removing 8,881 firms and 7,760 events). If that k is not unique, use the
smallest such k. A k whose removal set is empty or trivial, fewer than 100 firms or zero
events, is excluded from the trigger entirely and reported as non-informative rather than as
a pass.

**Effect on the recorded verdict.** None. Under the amended trigger the k = 6 comparison is
evaluated: placebo 2.7738 to 2.7888, observed 0.70278, far outside. A3 remains **SURVIVES**,
and now rests on a comparison that could have failed.

**What this amendment does not do.** It does not revisit A3's first OVERTURNED trigger, its
controls, its admissibility or its verdict, and it does not apply retrospectively to any
other attack. The k = 647 numbers stay on the record in `V2-RUN.md` and are not to be cited
as evidence either way.
