# UK-1a, adversarial protocol v2: ADJUDICATION

Written 2026-08-07 by the ADJUDICATOR, who wrote neither `ATTACK-REGISTER-V2.md` nor
`V2-RUN.md` nor any analysis in this workspace. Target journal Data and Policy.
Sources read from disk: the register, `results/v2_results.json`, `attacks/V2-RUN.md`,
`manuscript/MANUSCRIPT.md`, `README.md`, `manuscript/response-to-reviewers.md`.

Everything below that carries a number was recomputed here from
`data/processed/*.parquet` with an IRLS logit and a CR1 cluster sandwich written for
this adjudication, importing nothing from `code/03_analysis.py` or `code/v2/`.
Scripts: `adj_recompute.py`, `adj_a1.py`, `adj_a3.py`, `adj_a9.py`, `adj_m4x.py`,
`adj_a5a6.py` in the session scratchpad.

## 1. Admissibility

| Attack | Claim | Control FALSE | Control TRUE | Admissible |
|---|---|---|---|---|
| A1 | C1 | 19 of 20 OVERTURNED (registered 19 of 20) | joint p 3.9e-10 (< 1e-3) | yes |
| A2 | C2 | monotone prob 0.0020 (< 0.05) | 0.9903 (>= 0.80) | yes |
| A3 | C3 channel | random size-matched removal leaves band A 2.426 (> 1.50) | recovery 200 of 200 (>= 0.80), band A 0.456 | yes |
| A4 | C3 label | passes | **FAILS**: the six documented formation-agent premises return ZUNIKH, TUTOR, TICKETS, LUCID and no formation-agent vocabulary | **no** |
| A5 | C5 | 2019-onward band F 1.091 (0.657 to 1.812), interval covers 1.0 | band F 2.041, 2.081, 2.067, all significant | yes |
| A6 | C4, C5 | detects insufficient clustering (p 0.039 premises, 0.431 building) | band F significant at every level | yes, deviation recorded |
| A7 | C7 | 100 per cent of corrupted numbers flagged | 0.065 per cent (< 1 per cent) | yes |
| A8 | C8 | **FAILS**: thinned design returns MDE 1.737, not above the registered 2.00 | not run | **no** |
| A9 | C6 | band A significant at 0 of 12 points | no N at most 5 loses significance | yes |

Seven admissible, two inadmissible. A4 and A8 are inadmissible on the register's own
rule, so C3's institutional label and C8 are UNTESTED, which is not the same as true.
Both failures are informative rather than coding faults: token lift can only see an
institution that renames its residents, and thinning to 116 events leaves band F with 2,
at which point the cluster sandwich falls below the iid standard error and the control
cannot reach its own threshold.

A6's control FALSE deviation is accepted. The registered building level holds 1.485
firms per cluster, so a design effect of 3 is arithmetically unreachable there; the
control was run at the finest ladder level that can carry it, selected by a printed
rule, and it discriminated.

## 2. Verdicts, mechanical

| Attack | Registered condition | Computed | Verdict |
|---|---|---|---|
| A1 | SURVIVES if joint p < 0.01 and both endpoint interaction intervals exclude 1.0 | joint p 0.000455; band A x S 4.575 (1.320 to 15.850); band F x S 0.172 (0.059 to 0.503) | **SURVIVES** |
| A2 | WEAKENED if monotone probability 0.50 to 0.80 | 0.7191, 2 of 5 adjacent contrasts significant | **WEAKENED** |
| A3 | SURVIVES if at some k band A < 1.00 and outside the placebo | band A 0.7028 at k = 6 against placebo 2.774 to 2.784 | **SURVIVES** |
| A4 | inadmissible | 4 insolvency tokens, 9.83 per cent of flagged addresses | **UNTESTED** |
| A5 | SURVIVES if band F > 1.380 with p < 0.05 in all three | 1.927, 2.719, 2.035; band by decade p 0.765 | **SURVIVES** |
| A6 | SURVIVES if p < 0.01 at every level with >= 50 clusters and the refilter stays inside 1.380 to 2.999 | p at most 4.5e-4 at nine levels; refilter 1.906 (1.243 to 2.922) | **SURVIVES** |
| A7 | SURVIVES if malformed < 5 per cent everywhere and narrowing < 5 points | 0.12 per cent, spread 0.56 pp, narrowing -0.01 pp | **SURVIVES** |
| A8 | inadmissible | MDE band F 1.633, band E 1.247 | **UNTESTED** |
| A9 | SURVIVES if band A holds p < 0.05 for every N at most 5 and first loss at N >= 8 | p 0.043, 0.0084, 0.0148, 0.0070, 0.0055; first loss N = 9 | **SURVIVES** |

Six SURVIVES, one WEAKENED, none OVERTURNED, two UNTESTED. The ANALYST's verdicts are
confirmed in every case.

## 3. Recomputation: what was rebuilt and what it returned

Rebuilt independently, agreeing to the printed digits unless stated.

| Object | Manuscript | Rebuilt here |
|---|---|---|
| Table 9 M1 band A | 0.466 (0.271 to 0.799), p 0.0055 | 0.46558 (0.27135 to 0.79882), p 0.0055122 |
| Table 9 M1 band F | 2.034 (1.380 to 2.999), p 3.4e-4 | 2.03384 (1.37952 to 2.99851), p 3.3783e-4 |
| Table 9 iid column | band A 0.0014, band F 0.00014 | 0.001442, 0.0001435 |
| Table 10 M4 band A | 2.518 (0.861 to 7.359), p 0.092, iid 1.5e-73 | 2.51760 (0.86128 to 7.35915), 0.091584, 1.497e-73 |
| Table 10 M4 band F | 0.643 (0.350 to 1.180), p 0.154 | 0.64262 (0.34982 to 1.18048), 0.1541 |
| Table 6, all six strata | 0.86, 0.92, 1.33, 1.79, 4.95, 0.25 per cent | identical, event counts identical |
| 74.1 per cent of T1 events at IP addresses | 8,123 of 10,955 | 74.15 per cent |
| Table 7 M4x1 / M4x2 | band A 0.522 / 0.761 | 0.52185 / 0.76087 |
| Table 12 M1x | band A 0.462, band D 1.098 (p 0.25), band F 2.131 (p 1.7e-4) | 0.46243, 1.09782 (0.24988), 2.13063 (1.7088e-4) |
| Table 11 threshold path | N = 1, 2, 3, 5, 10 | identical, and N = 4 gives 0.454 (p 0.0070), band F 1.875 |
| Table 3 match tiers | 485,517 / 109,183 / 485,112 and T2, union | identical |
| Table 13 gazette link rates | 79.51, 46.42, 31.52, 28.07, 65.57 | identical |
| Table A2, A3 | every row | identical |
| Concentration descriptives | 5,633,517 over 2,732,427; max 75,522; 81.36 / 39.46 / 60.54; mean 2.06; 90/99/99.9 pct 2/12/136 | identical |
| A1 joint Wald | 0.00045466 | 0.000454661, chi2 24.327 on 6 df |
| A3 at k = 6 | 8,881 firms, 7,760 events, band A 0.70278 | identical; k = 647 removes 1 firm, 0 events, band A 2.51766 |
| A5 (b) 2019 onward | n 106,436, band F 2.719 (1.331 to 5.556) | n 106,438, 2.71918 (1.33078 to 5.55609) |
| A6 refilter | n 140,343, band F 1.906 (1.243 to 2.922) | see below |

Two notes on the last two rows. A5 (b) differs by two firms, a tie-break on which
certificate is "latest" where two share a lodgement date; immaterial to the verdict. The
A6 refilter was rebuilt with a deliberately harsher key, postcode plus primary number
with no fallback where the number is missing, which drops 18.5 per cent of firms rather
than 6.4 per cent: band F 1.968 (1.256 to 3.082), p 0.0031. Both constructions leave band
F inside the reported interval, so A6 SURVIVES under two independent refilters.

**No error was found in the manuscript's arithmetic.** One rounding slip: Table 8 gives
the band A unadjusted rate as 0.706 per cent where 20 of 2,835 is 0.7055, double-rounded
from the pipeline's own four-decimal output. It changes nothing.

This is the first paper in the v2 reverification whose recomputation returned no
substantive discrepancy.

## 4. What the abstract may and may not say

Sentence by sentence, against the adjudicated set.

**Carried.** The join inverts the gradient (A1, tested as a difference for the first
time: the two gradients differ jointly at p 0.00045 and at both endpoints, where the
paper had only compared two separately estimated models by eye). The mega-agents are not
the cause. The naive model's significance is an artefact of unclustered errors and the
filtered model survives clustering (A6, at nine levels from premises to local authority
and under two refilters). The concentration measurements.

**Not carried as written, three sentences.**

1. "can produce a **precisely estimated** and wrong-signed effect". True only of the iid
   column the paper itself declares wrong. Under the paper's own stated inference no M4
   band term is distinguishable from the null: band A 2.518 (0.861 to 7.359), p 0.092;
   band F 0.643 (0.350 to 1.180), p 0.154. The abstract's own eighth sentence and the
   visual abstract caption say so. The wrong sign is real; the precision is not.
2. "Restricting to registered addresses hosting at most five companies restores a
   **monotone** gradient". A2 WEAKENED: monotone probability 0.7191, and 2 of the 5
   adjacent contrasts are individually significant (B to C p 0.319, D to E 0.199, E to F
   0.064). Section 7.3 already qualifies this to the A-through-F endpoints. The abstract
   does not, and must.
3. "by **insolvency practitioners'** offices, to which failed companies' registered
   addresses **migrate** on the appointment of an office-holder. Address concentration is
   therefore partly an **outcome**". Two separable defects. The label is UNTESTED: A4's
   instrument could not recover a known institutional signature and so cannot certify
   this one. The temporal direction is not measurable in this workspace at all, as the
   register records: one snapshot at 2026-07-01, no address history, no dissolution date.
   Section 8's opening already concedes the regressor is measured after the outcome for
   every firm. What A3 certifies is narrower and still worth the abstract: a screen built
   only on **other** firms at the address, never on the focal firm's own status, removes
   the inversion (band A 2.518 to 0.703) where an event-matched removal of the same
   8,881 firms and 7,760 events from elsewhere moves it the other way (2.774 to 2.789).

If sentence 3 is repaired, section 1's "reverse causality induced by the linking
variable is ... the specific, **measured** claim of this paper" and the conclusion's
"the mechanism is now **measured** rather than suspected" must go with it. The channel is
measured. The direction is institutional, cited to law and guidance, and not measured
here.

## 5. Three claims that survive no admissible attack and must not be carried

None was OVERTURNED. Each fails a protocol rule rather than a falsification condition,
which is why the attack register flagged all three before any attack ran.

1. **The three-address decomposition** (contribution 2, section 6.4, conclusion: "three
   addresses out of 2.7 million account for the band A inversion"). The triple is
   selected on band A, on IP-signature status, which is defined on the outcome, and on
   size, then reported to move the band A coefficient. Protocol v2 rule 1 makes
   hand-written candidate lists inadmissible. The arithmetic is correct, 2.518 to 0.522,
   and rebuilt here; the inference is not evidence. A3 is the derived replacement and
   should take its place in both the contribution list and the conclusion.
2. **"The M6 null points away from an energy-operating-cost channel"** (section 7.6,
   section 2, conclusion). A8 was to supply the power warrant and is inadmissible, so the
   null has none. The recorded minimum detectable band F by intensity interaction is
   1.633: the design cannot exclude a 63 per cent steepening of the gradient. State that
   and call the null underpowered, as section 7.7 already does for the Gazette outcomes.
3. **"The choice is evidence-based rather than tuned"** (section 5.5). A9 vindicates the
   threshold on band A: every integer to 5 is significant, N = 4 was run for the first
   time, and the first loss is at N = 9, three integers past the defended cut. But the
   same sweep shows band F is at its maximum over all 51 grid points exactly at N = 5,
   2.034 against 1.875 at 4 and 1.971 at 6, and that the least favourable point inside
   the claimed-stable region is N = 1 at p 0.043. Both belong in section 7.5. The
   threshold is not a knife edge and it is also the best available cut for the headline
   number; a referee will find that in ten minutes.

## 6. A3's second trigger is degenerate and should be amended in the open

The register's second OVERTURNED trigger is evaluated at "the k that removes the fewest
firms". That is k = 647, which removes one firm and no events. Rebuilt here: observed
band A 2.51766 against a placebo running 2.517589 to 2.5176005, outside by six parts in
a hundred thousand. It did not fire, so the verdict stands, but at that k neither arm
does any work and the comparison is numerical noise. A3's SURVIVES rests entirely on the
k = 6 comparison, which is decisive. Amend the trigger to name the k that minimises band
A, or the smallest k with a non-trivial removal, and record the amendment.

One number the sweep prints that neither the paper nor the register asks for: under
address clustering band A is nowhere distinguishable from 1.0 across the whole sweep,
from 2.518 at p 0.092 to 0.703 at p 0.357. The mechanism claim is carried by point
estimates against a placebo, not by intervals, and section 6 should say so.

## 7. Documentation

`README.md` still presents the withdrawn Rev 1 story as current: M4 band A 2.62 and M1
0.53 at "p < 1e-77", "n = 148,594 estimated" (the listwise-deletion sample the revision
withdrew as selection on the outcome), and "Attenuation is monotone in the concentration
threshold and stable at N at most 5", the sentence referee 1 showed to be false. It also
carries a stale "G2 (results-real), manuscript in progress" status line. Protocol v2
requires withdrawal to be repository-wide, and the manuscript promises a citable archive
of this repository with the submission, so the archive would contradict the paper.
`RESULTS.md` and the referee files treat the same numbers correctly, as withdrawn
history.

## 8. What the paper gains

Three things the revision declined or never ran now exist and pass, and all three should
be in the manuscript because each closes a referee's objection.

- Referee 2's certificate-vintage controls, declined in `response-to-reviewers.md` R2
  Major 2 on the ground that "neither was part of the recomputed pipeline": band F 1.927
  (1.281 to 2.898) with lodgement-year fixed effects, 2.719 (1.331 to 5.556) on 2019
  onward, 2.035 (1.380 to 3.001) with transaction-type fixed effects, band by decade
  p 0.765.
- The clustering ladder the paper's own section 5.3 said it needed: nine levels from
  premises to local authority, band F p between 2.1e-4 and 4.5e-4 throughout, and the
  postcode-plus-primary-number refilter, band F 1.906 (1.243 to 2.922). Worth reporting
  with the qualification the numbers carry: band F's standard error moves only between
  0.1915 and 0.2023 against 0.1867 iid, because in the filtered sample dependence has
  almost nowhere to live.
- Referee 1's leave-self-out screen, named in section 7.6 as "the natural refinement"
  and never run, with an event-matched placebo.

## 9. Verdict

Nine attacks, seven admissible, six SURVIVES, one WEAKENED, none OVERTURNED, two
UNTESTED. Certified: C1, C3's channel, C4, C5, C6, C7. Weakened: C2. Untested: C3's
institutional label, C3's temporal order, C8.

Every number in the manuscript that was rebuilt here reproduces, including the headline
2.034 (1.380 to 2.999). The paper's three strongest contributions, the concentration
measurement, the clustering diagnostic and the threshold rule, are all carried by
attacks shown capable of failing.

**Still submission ready: no.** Three abstract sentences cannot go to a portal unchanged,
and three further claims in the body must be replaced or qualified.

**Honest ladder: Data and Policy, after the repairs in section 10, not below it.** No
stated contribution was falsified, no headline number is wrong, and the repairs are
sentence-level plus three new robustness results the paper already possesses. This is
not a batch A outcome and should not be given a batch A ladder drop.

## 10. Required changes, file and claim

1. `manuscript/MANUSCRIPT.md`, abstract sentence 2: drop or qualify "precisely
   estimated". True only under the iid inference the paper declares wrong.
2. `manuscript/MANUSCRIPT.md`, abstract sentence 4: "monotone" becomes an endpoint
   statement, A through F, as section 7.3 already has it. A2 WEAKENED at 0.7191.
3. `manuscript/MANUSCRIPT.md`, abstract sentences 6 and 7, section 1 paragraph 3,
   section 2, conclusion paragraph 2: the label "insolvency practitioners' offices" is
   untested (A4 inadmissible) and the migration direction is not measured here. Replace
   "measured" with the A3 result, which is stronger than what the paper currently offers.
4. `manuscript/MANUSCRIPT.md`, section 1.1 contribution 2, section 6.4, conclusion:
   withdraw the three-address decomposition as evidence. Hand-selected candidate list,
   v2 rule 1. Substitute A3.
5. `manuscript/MANUSCRIPT.md`, section 7.6 and conclusion: withdraw "points away from an
   energy-operating-cost channel". Report the minimum detectable interaction, band F
   1.633, and call the null underpowered.
6. `manuscript/MANUSCRIPT.md`, section 7.5 and 5.5: print that band F is maximal over the
   whole 51-point grid at the chosen N = 5 and that N = 1 is the least favourable point
   inside the claimed-stable region at p 0.043; add N = 4.
7. `manuscript/MANUSCRIPT.md`, section 6: state that band A is nowhere individually
   distinguishable from 1.0 under address clustering, so the mechanism rests on point
   estimates against a placebo.
8. `README.md`: remove the withdrawn Rev 1 numbers and the stale status line. Withdrawal
   is repository-wide.
9. `manuscript/MANUSCRIPT.md`, new robustness rows: the A5 vintage controls, the A6
   ladder and refilter, the A3 leave-self-out screen. Additive, and each answers a
   referee.
10. `attacks/ATTACK-REGISTER-V2.md`: append an amendment to A3's second OVERTURNED
    trigger, which is degenerate at k = 647.
11. `manuscript/MANUSCRIPT.md`, Table 8: band A rate 0.705, not 0.706.

## 11. Cross-paper finding, for batch B

Verified here by reading the shared file, not asserted. `companies_basic.parquet` holds
`address_line1`, `post_town`, `county`, `country` and `postcode` over 5,734,779 rows and
nothing else of the address: no normalised key, no address lines 2 and 3, no
concentration measure. UK-1a re-reads the raw CSV for exactly this reason. So UK-02,
UK-07, UK-08 and UK-11 cannot have applied this paper's screen, and any claim that they
are protected by it is false as things stand. The defect does not travel into C1 to C6.
It travels outward.
