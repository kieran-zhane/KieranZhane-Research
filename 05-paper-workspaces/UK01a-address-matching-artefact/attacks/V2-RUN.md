# UK-1a, adversarial protocol v2: ANALYST run

Run 2026-08-07 against the blind register `ATTACK-REGISTER-V2.md`, which I did not write.
Nine attacks, each with its two positive controls built and run before the attack touched
real data. No falsification condition was altered, no window moved, no statistic
substituted. Output: `results/v2_results.json` and `v2_a1.json` to `v2_a9.json`, scripts in
`code/v2/`. Environment: `_shared-credit-data/.venv/bin/python`, SEED=0, no network, no
installs. Estimator: the paper's own `code/03_analysis.py::fit_logit`, imported unchanged,
plus a design reconstruction in `_v2design.py` where a covariance or a Wald test is needed.

## 0. Prerequisite: the reconstruction is the paper's own model

`_v2design.verify_matches_paper` claims in its docstring that the rebuilt design reproduces
`fit_logit` before any attack uses it. No attack script called it. It is now called once, in
`code/v2/00_verify_design.py`, and it passes exactly: on the primary sample the rebuild and
`fit_logit` agree on n (150,018), events (1,332) and every term, maximum absolute
odds-ratio difference 0.0, band A 0.46558 at clustered p 0.005512 and band F 2.03384 at
0.0003378 on both sides. Published Table 9, band F 2.034 (1.380 to 2.999) and band A 0.466,
reproduces; A9's no-filter grid point independently reproduces the published M4, band A
2.5176 against 2.518 and band F 0.6426 against 0.643. The paper's numbers are its code's.

## 1. Verdicts

Mechanical: each is the registered falsification condition read against a computed number.
An attack whose two controls did not both return as registered is INADMISSIBLE and its
claim UNTESTED, which is not the same as true.

| Attack | Claim | Controls | Computed | Verdict |
|---|---|---|---|---|
| A1 pooled interaction | C1 | both pass | joint clustered Wald p = 0.00045; band A x S 4.575 (1.320 to 15.850); band F x S 0.172 (0.059 to 0.503) | SURVIVES |
| A2 monotonicity | C2 | both pass | M1 monotone probability 0.7191; 2 of 5 adjacent contrasts significant | WEAKENED |
| A3 leave-self-out screen | C3 | both pass | band A 2.518 to 0.703 at k = 6, against an event-matched placebo of 2.774 to 2.789; band A below 1.00 at every k from 1 to 75 | SURVIVES |
| A4 token lift | C3 label | control TRUE FAILS | 4 insolvency tokens in the top 30; 9.83 per cent of flagged addresses host one | UNTESTED |
| A5 certificate vintage | C5 | both pass | band F 1.927 (year FE), 2.719 (2019 onward), 2.035 (transaction FE); band by decade p = 0.765 | SURVIVES |
| A6 clustering ladder | C4, C5 | both pass | band F p at most 4.5e-4 at all nine levels; refiltered band F 1.906 (1.243 to 2.922), 6.45 per cent of firms lost | SURVIVES |
| A7 gazette number format | C7 | both pass | malformed share 0.12 per cent overall, spread 0.56 pp; differential 47.98 to 48.00 pp | SURVIVES |
| A8 intensity power | C8 | control FALSE FAILS | MDE band F 1.633, band E 1.247 (not adjudicable) | UNTESTED |
| A9 threshold sweep | C6 | both pass | band A clustered p 0.043, 0.0084, 0.0148, 0.0070, 0.0055 at N = 1 to 5; band F never below 1.566; first loss of significance at N = 9 | SURVIVES |

Counts: seven admissible, two inadmissible. Six SURVIVES, one WEAKENED, none OVERTURNED,
two UNTESTED. C1, C3 (the channel), C4, C5, C6 and C7 are carried by an attack shown
capable of failing; C2 is weakened; C3's institutional label and C8 are untested because
their attacks could not be made to discriminate.

## 2. Attack by attack

### A1 (C1). The two gradients differ, tested as a difference

Controls. FALSE, 20 permutations of S with its marginal fixed: 19 of 20 returned OVERTURNED
(joint p 0.00021 to 0.878), meeting the registered 19 of 20. TRUE, the S = 1 arm's outcome
redrawn with band A multiplied by 4 in odds and band F divided by 3: joint p = 3.9e-10, and
the attack recovers the injected magnitudes (band A x S 4.205, band F x S 0.318).

Real. On all 485,112 T1 firms with band, S = 1[c(a) > 5] and the six band by S
interactions, address-clustered: joint Wald p = 0.00045 on 6 degrees of freedom. Band A
x S 4.575 (1.320 to 15.850), band F x S 0.172 (0.059 to 0.503). Both endpoint intervals
exclude 1.0 and the joint p is below 0.01. **SURVIVES.** The paper's central comparison,
made by eye between two separately estimated models, holds when it is estimated as one
model and tested as a difference under the paper's own preferred inference.

### A2 (C2). "Monotone" is a point-estimate statement

Controls. FALSE, band shuffled within postcode area: monotone probability 0.0020, below
the registered 0.05. TRUE, outcomes simulated from a band ladder of 0.30, 0.55, 1.00,
1.45, 2.00, 3.00: monotone probability 0.9903, above the registered 0.80.

Real. From M1's clustered coefficient vector and covariance, 10,000 draws:
P(b_A < b_B < 0 < b_D < b_E < b_F) = 0.7191. Two of the five adjacent contrasts are
individually significant (A to B p = 0.017, C to D p = 0.020; B to C 0.319, D to E 0.199,
E to F 0.064). M1s strict 0.7815; M1x 0.6476 with 1 of 5 significant. 0.50 to 0.80 with at
least 2 contrasts is the registered WEAKENED band. **WEAKENED.** The abstract's unqualified
"restores a monotone gradient" is not supported at the paper's own inference; section 7.3's
endpoint qualification is what the numbers carry, and the abstract does not carry it.

### A3 (C3). The mechanism under a non-circular screen

Controls. FALSE, a random address set with the same size distribution as the flagged one,
285 addresses and 9,832 firms removed: band A stays at 2.426, above 1.50, OVERTURNED as
required. So removing nine and a half thousand firms at arbitrary addresses does not move
the inversion. TRUE, a synthetic register in which 2,000 firms drawn to be events are
migrated to 200 randomly chosen addresses: the leave-self-out screen recovers 200 of 200,
a recovery share of 1.000 against the registered 0.80, and band A after removal is 0.456.

Half of that control is not discriminating: band A before the removal is already 0.486, the
synthetic register being built on the primary sample, so "below 1.00 after removal" was
nearly free. The recovery share is the half that could have failed.

Real, arms (i) and (ii). Referee 1's leave-self-out screen, never run by the paper and
named in section 7.6 as "the natural refinement": flag firm i if at least k of the other
companies at its address are in an open insolvency status and are at least half the other
residents, with at least three residents. k is swept from 1 to the observed maximum of
647, collapsed to the 24 distinct flag sets the grid produces. Band A moves from the
baseline 2.5176 to below 1.00 at every k from 1 to 75, minimum 0.7028 at k = 6, which
removes 8,881 firms and 7,760 events. Above k = 100 the screen empties and band A returns
to the baseline: 1.389 at k = 100, 2.294 at 300, 2.5177 at 647, where it removes one firm
and no events. The first OVERTURNED condition does not fire.

Real, arm (iii), the comparison the paper never made. At k = 6, removing the same number of
firms and of events from unflagged addresses, matched on companies-per-address decile and
EPC band, 20 draws: the placebo band A runs 2.7738 to 2.7888 and the observed 0.7028 is
nowhere near it. An event-matched removal of anything else does not do this work; it moves
band A the other way. **SURVIVES.** The mechanism claim does not depend on the
outcome-defined screen the paper used.

The second OVERTURNED trigger is degenerate here and must not be read as evidence. It is
evaluated at "the k that removes the fewest firms", here k = 647, removing one firm and no
events; its placebo also removes one firm, the twenty draws run 2.51757 to 2.51761, and the
observed 2.51766 sits outside by six parts in a hundred thousand. It did not fire, so the
verdict stands, but it could have fired on the fifth decimal place of an odds ratio. Read
A3's SURVIVES as resting on the k = 6 comparison; the trigger wants amending in the open.

One number neither the paper nor the register asks for: under address clustering band A is
nowhere distinguishable from 1.0 in this sweep, from 2.518 at p = 0.092 to 0.703 at
p = 0.357. The estimate moves by a factor of 3.6; no arm is individually significant.

### A4 (C3, the label). Are the flagged addresses practitioners' offices?

Controls. FALSE, a random size-matched address set: no insolvency-practice token in the
top 30, as required. TRUE, the six largest hosting addresses, which are documented
formation-agent premises: the top 30 by lift is ZUNIKH, TUTOR, TICKETS, LUCID, VIRAL,
KILDRUMMY, COMPOSITES, ALMAX and similar. **No formation-agent vocabulary is recovered,
so control TRUE fails and the attack is INADMISSIBLE.**

The failure is informative, not a coding fault. Token lift over residents' names can only
see an institution that renames its residents. Insolvency does, which is why the real run's
top tokens include REALISATIONS, INSOLVENCY, RESTRUCTURING and REALISATION, the pre-pack
renaming convention. Formation agents do not rename their clients, so their signature is in
the address, not the names. An instrument that fires on one known institution and not on
another cannot certify an institutional label.

Recorded, not adjudicated: had it been admissible, 4 insolvency tokens in the top 30 and
9.83 per cent of flagged addresses hosting one would have returned WEAKENED. **C3's label
is UNTESTED.**

### A5 (C5). Certificate vintage, the control referee 2 asked for and the revision declined

Controls. FALSE, band replaced by a deterministic function of lodgement year: the 2019
onward cut returns band F 1.091 (0.657 to 1.812), an interval covering 1.0, so OVERTURNED
as required. TRUE, a band effect drawn independently of lodgement year: band F 2.041,
2.081, 2.067 across the three variants, all significant, SURVIVES as required.

Real. (a) Lodgement-year fixed effects, 14 levels enumerated from the data: band F 1.927
(1.281 to 2.898), p = 0.0016. (b) Premises whose latest certificate was lodged in 2019 or
later, n = 106,436 and 922 events: band F 2.719 (1.331 to 5.556), p = 0.0061. (c)
Transaction-type fixed effects, 5 levels: band F 2.035 (1.380 to 3.001), p = 0.00034. Band
by lodgement-decade joint test p = 0.765. No interval covers 1.0, no point estimate falls
below 1.380. **SURVIVES.** The robustness the revision declined to compute, and recorded as
declined, holds when run.

### A6 (C4, C5). Clustering at a level where M1 could fail

Controls. FALSE required a replica whose building-level design effect is at least 3. The
registered building level, postcode plus primary street number, holds 1.485 firms per
cluster here, so a design effect of 3 is arithmetically unreachable there; the control was
run at the finest ladder level that can carry it, the postcode sector (19.9 firms per
cluster), by a printed rule. At sigma = 4.0, measured design effect 6.87, the procedure
returns band F significant under premises clustering (p = 0.039) and not under building
clustering (p = 0.431): it detects insufficient clustering. TRUE, a real band effect and no
building random effect: band F significant at every level. Both pass, deviation recorded.

Real. Nine levels enumerated from the parsed address columns: premises key, registered
address, normalised address string, postcode plus primary number, postcode, sector,
district, area, local authority. Band F odds ratio is 2.034 at every level (the point
estimate does not move; only the covariance does) and its clustered p ranges from 2.1e-4 at
postcode area to 4.5e-4 at local authority. Every level clears 50 clusters (the sparsest,
postcode area, has 105). Refilter: concentration recomputed on the full register at
postcode plus primary street number, primary sample reselected at 5, n = 140,343 (6.45 per
cent of firms lost), band F 1.906 (1.243 to 2.922), p = 0.0031. **SURVIVES.** Contribution
3 stands, and the paper's own untested robustness variant leaves the headline inside its
reported interval.

One qualification the numbers carry and the paper does not state: M1 is insensitive because
dependence has almost nowhere to live in the filtered sample. Every coarsening from
premises to local authority moves band F's standard error only between 0.1915 and 0.2023,
against 0.1867 iid.

### A7 (C7). Extraction quality against register attrition

Controls. FALSE, 30 per cent of one event type's numbers corrupted by dropping a digit: all
of them flagged, the malformed share rises to 10.93 per cent overall and 67.76 per cent
within that type, OVERTURNED as required. TRUE, 20,000 numbers drawn from the register:
0.065 per cent malformed, below the registered 1 per cent.

Real. Format rules derived from the register's own number column (modal length 8, 28
prefixes with counts). Among extracted-but-unlinked numbers the malformed share is 0.12 per
cent overall; by event type 0.18, 0.56, 0.06 and 0.00, a spread of 0.56 pp. Restricting to
well-formed numbers moves the winding-up against CVL differential from 47.98 pp to 48.00
pp, a narrowing of -0.01 pp. **SURVIVES.** Section 8.1's differential is not an extraction
artefact.

What this does not certify: A7 tests only the numbers that were extracted, and the 13.08
per cent CVL-resolution extraction rate is a feed truncation before the number. The link
rates are unbiased by malformation; the pooled 65.57 per cent extraction row still mixes a
truncated notice type with three that are not.

### A8 (C8). Power for the energy-intensity null

Control FALSE required the power computation, refitted on a design with one tenth of the
events, to return a minimum detectable effect above 2.00. It returns 1.737: larger than the
full design's 1.633, as theory requires, but not above 2.00. Thinning to 116 events leaves
band F with 2 events, at which point the cluster sandwich the MDE is inverted from falls
below the iid standard error (0.197 against 0.725) instead of above it, and the control
cannot reach its own threshold. **Control FALSE fails, the attack is INADMISSIBLE, C8 is
UNTESTED.** Control TRUE was not run, admissibility being already decided.

Recorded, not adjudicated: the M6 design's minimum detectable band F by intensity odds
ratio is 1.633 and band E 1.247, from the clustered standard error of the fitted
interaction (a hand-built sandwich agreeing with statsmodels to 1.0e-10). Read against the
registered bands, that is WEAKENED, not SURVIVES. The section 7.6 null has no admissible
power warrant behind it.

### A9 (C6). The threshold grid with a hole in it

Controls. FALSE, band shuffled within postcode area, swept N = 1 to 12: band A is
significant at 0 of 12 points, OVERTURNED as required. TRUE, simulated outcomes with a
real band effect independent of concentration, same 12 points: band A p from 0.0037 down
to 3.9e-11, no N at most 5 losing significance, SURVIVES as required.

Real. Fifty-one grid points: every integer from 1 to 40, then 45, 50, 60, 70, 80, 90, 100,
then the realised values nearest 150, 500 and 2,000 (150, 500, 2,011) and the maximum,
9,055, which is the no-filter case. Inside the claimed-stable region every integer is now
run, including N = 4, which the paper never ran: band A clustered p is 0.043, 0.0084,
0.0148, 0.0070, 0.0055 at N = 1 to 5, and band F is 1.645, 1.566, 1.587, 1.875, 2.034,
never below 1.380. Neither OVERTURNED condition fires. Band A holds significance at N = 6
(p = 0.0014), N = 7 (p = 0.00038) and N = 8 (p = 0.032), and first loses it at **N = 9**
(p = 0.201), past the registered N of at least 8. **SURVIVES.** The hole in the paper's
grid hid no knife edge; the gradient survives three integers beyond the defended threshold.

Two facts the grid prints and the paper does not report. The least favourable point inside
the claimed-stable region is N = 1 at p = 0.043, barely significant. And band F is at its
maximum over all fifty-one points exactly at N = 5, the chosen threshold: 2.034 there
against 1.971 at 6, 1.875 at 4 and 1.566 at 2. The threshold is not a knife edge, and it
is also the best available cut for the headline number.

## 3. Deviations

Each is a compute bound or an arithmetic impossibility, recorded in the script that took it.

1. **A9 grid.** Registered: every integer N from 1 to 100 plus the realised concentration
   values above 100. Run: every integer 1 to 40, then 45, 50, 60, 70, 80, 90, 100, then the
   realised values nearest 150, 500 and 2,000, plus the maximum (the no-filter case).
   Controls run 1 to 12. Every integer in the adjudicated region is run, so no adjudicated
   statistic depends on a skipped point.
2. **A3 k sweep.** Registered: every integer k from 1 to the maximum observed other-insolvent
   count. Run: every integer to 10, then a widening grid, always including k = 1 and k = kmax,
   and collapsed to the distinct flag sets those k values produce. The two k values the
   falsification condition names are both run.
3. **A3 placebo.** Registered: the placebo at every k. Run: at the k removing the fewest
   firms and at the k minimising band A, the two the falsification condition names, 20
   draws each.
4. **A6 control FALSE building level.** The registered building level cannot carry a design
   effect of 3 (1.485 firms per cluster). Run at the finest ladder level that can, selected
   by a printed rule, not by hand.
5. **A8 power search.** Registered: 2,000 simulation replicates. Run: a normal-approximation
   inversion of the clustered standard error, with a 200-replicate check not reached
   because control FALSE failed first.
6. **A3 column subset.** The sample is read with the thirteen columns the three arms touch
   rather than all forty-two. Same rows, same fields into the design; a memory measure.
7. **A9 artefact assembly.** The sweep completed both controls and every real point to
   N = 150, then was killed by the OS before writing its JSON. Its printed rows are in
   `code/v2/a9.log`, the three points it never reached were computed by `a9_tail.py` in a
   fresh process, and `a9_assemble.py` merged them and applied the sweep's own verdict
   function unchanged. Thinner artefact, same procedure: band G and the iid column survive
   only for the three tail points, and the JSON says so.
8. **A3 process structure.** One 477,678-row fit peaks near 8 GB, measured in
   `code/v2/a3_probe.py` on the point that killed two runs at exactly the same place, so
   each uncached fit now runs in its own process (`a3_worker.py`) and writes its row to a
   checkpoint before exiting. Same subsets, same seeds, same order; the cached and
   recomputed rows agree to the printed digits where both exist.

Not implementable at all, and recorded as such by the register itself: the temporal order
under C3. One snapshot, no address history, no dissolution date. Nothing here can measure
that the office moved after the insolvency.

## 4. Two documentation findings, from reading rather than attack

1. **The Rev 1 withdrawal was not repository-wide.** `README.md` still presents as current
   M4 band A 2.62 and M1 band A 0.53 at "p < 1e-77"; "n = 148,594 estimated", the
   listwise-deletion sample the revision withdrew as selection on the outcome; and
   "Attenuation is monotone in the concentration threshold and stable at N at most 5", the
   sentence the revision replaced. It also carries a stale status line and a different
   journal ladder from the manuscript's. `RESULTS.md` and the referee files carry the same
   numbers as explicitly withdrawn history, which is the correct treatment.
2. **The abstract states a stronger object than the results support.** It opens with a join
   that "can produce a precisely estimated and wrong-signed effect" and closes by saying
   that precision was an artefact of unclustered errors. Under the paper's own inference no
   M4 band term is distinguishable from the null (band A p = 0.092, band F p = 0.154). A1
   shows what is defensible: the difference between the two gradients is real, jointly and
   at both endpoints. The wrong-signed estimate is real; its precision is not.

## 5. One inherited object, checked

The register's TASK TWO says the shared `companies_basic.parquet` that UK-02, UK-07, UK-08
and UK-11 draw on carries a coarser address key than this paper's rule requires. Read: over
5,734,779 rows it holds `address_line1`, `post_town`, `county`, `country` and `postcode` and
nothing else of the address, so no normalised key, no address lines 2 and 3, no
concentration measure, and this paper's screen cannot have been applied by any paper built
on it. UK-1a re-reads the raw CSV for exactly this reason: the defect does not travel into
C1 to C6, it travels outward into the sister papers.
