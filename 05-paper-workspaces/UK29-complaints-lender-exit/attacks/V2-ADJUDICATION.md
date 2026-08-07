# UK-29 adjudication, adversarial protocol v2

Written 2026-08-07 by the ADJUDICATOR, who wrote neither `attacks/ATTACK-REGISTER-V2.md`
nor `attacks/V2-RUN.md` nor any pipeline code. Sources read from disk: the register, the
run record, `results/v2_results.json`, `results/v2_a1.json` to `v2_a8.json`,
`manuscript/MANUSCRIPT.md`, `data/processed/cc_panel.csv` and `fos_panel.csv`.

Every number below headed "recomputed" was produced by an estimator written for this
adjudication that shares no fitting, event-construction or standard-error code with
`code/` or `code/v2/`: own roster match, own event rule, own Newton logistic with a
CR0 firm-clustered sandwich, own permutation machinery. Scratch scripts are outside the
workspace and results/ carries nothing new.

---

## 1 Admissibility, checked control by control against the register

Protocol v2 section 2: an attack is admissible only if the case built FALSE by
construction returns OVERTURNED and the case built TRUE by construction returns SURVIVES,
each at the rate the register fixed in advance. Either control failing makes the attack
inadmissible, its verdict void, and its claim UNTESTED, which is not the same as true.

| Limb | Control-F (need) | Control-T (need) | Admissible |
|---|---|---|---|
| A1 least favourable over the derived space | min at or below 1.50 200/200 (190) but argmin names the redrawn subset 7/200 (180) | min at or above 3.12 on 0/200 (190) | NO, both fail |
| A2 size-matched placebo null | 200/200 (190) | 189/200 (190) | NO, T short by one |
| A3 derived segment confound | 200/200 (190) | 100/200 (190) | NO |
| A4 1,000-complaint selection | is the false case by construction | interval covers 2.32 on 49/200 (190) | NO |
| A5 uphold divergence | 200/200 (190) | 185/200 (190) | NO |
| A6a manuscript numeric sweep | 7/10 (9) | 0 new flags | NO |
| A6b calendar arithmetic | 11/11 (11) | does not fire, Table 1 reproduces | YES |
| A7a conditional scale | 191/200 (190) | 61/200 (190) | NO |
| A7b peak at h = 1 | 187/200 (190) | 27/200 (190) | NO |
| A7c decay not composition | 200/200 (190) | 0/200 (190) | NO |
| A8 panel build | 19/200 (190) | 0/200 (190) | NO |

One of eleven limbs admissible. The counts in `results/v2_results.json` agree with the
register's thresholds in every row; no threshold was relaxed and no control was rerun
after failing.

Two admissibility rulings need stating rather than tabulating.

**A2 is inadmissible and the one-replicate margin does not rescue it.** 189 is not 190.
The register fixed the number before the run and the adjudication is mechanical. Section 3
records what A2 computed, because a near miss on a control is not a licence to ignore the
statistic, but it is not a verdict.

**A6b is admissible although the register supplied it no control.** The ANALYST built one
(displace an event to a 23-month gap: must fire; unmodified panel: must not fire and must
reproduce Table 1) and documented it as a deviation. Protocol v2 section 2 places
construction of the positive control with the ANALYST, the deviation is recorded in the
open, and the discarded first build (a fixed 12-month displacement, which does not make the
claim false for the two events whose gap already exceeds 36 months) is disclosed with its
reason. I accept the limb and, because it carries the only certification in this paper,
I recomputed its statistic from the raw panel columns myself rather than accepting it.

---

## 2 The one admissible verdict, recomputed

**A6b. C7, the calendar lead. SURVIVES. C7 is CERTIFIED.**

Recomputed from `end_year`, `end_month` and the roster exit years with no stored gap read:
the h = 4 window ends 25, 25, 25, 25, 25, 25, 28, 29, 32, 43 and 55 months before the first
day of the exit year. Minimum 25 against the registered floor of 24. Section 6.3's
"25 to 55 months" is exact. Table 1's months-to-exit-year column reproduces for all twelve
events at h = 0 (1, 1, 1, 1, 1, 1, 1, 4, 5, 5, 19, 22), including the 22 and 19 the text
attributes to Active Securities and Oakam.

The abstract's clause "at least two years before the exit year for every event" therefore
holds, on the eleven events the cut contains, and the abstract discloses in its own next
sentence that the cut excludes Wonga.

---

## 3 The ten inadmissible limbs: what stays unknown, and which way the evidence leans

Claims C1 to C6, C8 and C9 are UNTESTED. Two of the void computations bear on the paper
strongly enough that suppressing them would itself be a distortion.

**The size confound (C2, C5) is untested and the only near-admissible evidence runs against
the paper.** A2's registered condition was OVERTURNED if the size-matched null's median
odds ratio at h = 0 is at or above 2.25. The ANALYST computed a null median of 2.684.
I built my own size-matched null independently (pseudo-exiters drawn from distinct firms in
the same period and the same lagged within-period percentile decile, later rows dropped,
risk set rebuilt draw by draw, 1,000 draws at SEED = 0) and recomputed a null median of
2.350 with the observed 6.486, matched p 0.0010. Two independent implementations put the
placebo median above the registered 2.25 floor. Drawing a pseudo-exiter matched only on
lagged size already buys an odds ratio in the 2.3 to 2.7 range against a design whose own
12-event detectability floor is 2.25. Neither implementation is an adjudicated verdict,
and my h = 4 figures diverge sharply from the ANALYST's (I recover matched p 0.0010 where
the run records 0.209), which is itself a reason to lean on neither at that horizon. What
survives is a direction, not a number: the claim that the headline is not book size has no
admissible support and one consistent adverse signal at h = 0.

**The exposure build (C9) is untested and its largest single movement is disclosed
nowhere.** A8's computed variants move h = 4 from 3.124 to 2.373 when the 141
frequency-label rows are dropped, a fall of 24.0 per cent, inside the register's own
15-to-25 per cent WEAKENED band and just under its 2.00 overturn floor. The register's
Part 2 named the control rows' window parsing as the untested exposure before the run, and
it is where the movement is. Untested, but not reassuring.

---

## 4 Manuscript arithmetic, checked independently of every attack

An independent reimplementation reproduces the paper's numbers. Recomputed against
published values: headline odds ratio 6.5016 against 6.50, clustered interval 2.698 to
15.669 against 2.69 to 15.69, risk set 2,634 rows on 314 firms with 12 events; ladder
6.6112, 7.9146, 5.4312, 4.9414, 3.1243 against 6.61, 7.91, 5.43, 4.94, 3.12; balanced
11-firm ladder 6.052, 7.544, 5.335, 4.941, 3.124 against 6.05, 7.54, 5.33, 4.94, 3.12;
leave-Amigo-out 2.6331 against 2.63 and leave-Oakam-out 3.6041 against 3.60;
administrations-and-CVA 13.83 at h = 0 and 2.9751 at h = 4 against 13.8 and 2.98;
drop-cessation 4.1113 against 4.11; big-book 9.8724 over 655 pairs with AUC 0.8687 against
9.87, 655 and 0.869; AUC 0.8463 on 1,437 of 1,698 risk-set pairs and 0.7574 on 921 of
1,216 case-control pairs; nine of twelve in the top quintile and eight in the top decile;
maximum event z 1.8335 with 25 rows strictly above and a panel maximum of 2.6817;
per-1,000-accounts coverage 0 of 12 event rows, 0 of 83 exiter pre-exit rows and 22.93 per
cent of controls; Spearman median 0.0564 over 19 periods, range minus 0.1036 to 0.4901;
naive disappearance odds ratio 0.6049 on 165 events, restricted 2.3159 on 50; top-quintile
precision 2.947 per cent against a 6.233 per cent base; post-onset intensity up to 1.985
times the event row with Instant Cash Loans' 180,239-complaint annual return the extreme;
uphold deviation minus 12.75 to minus 13.98 points and an odds ratio of 0.7148 per ten
points; pooled uphold 25.55 against 41.56 per cent; 600,919 in 2025 H2; every Schoenfeld
floor (2.25, 2.33, 2.43, 3.14, 1.77) exact.

Every numeric literal in the abstract resolves to a leaf of the five stored results objects
within 0.5 per cent once the per-cent-versus-fraction convention is allowed; the single
apparent exception, 0.73, is 0.7263 rounded. The A6a sweep's unmatched list is a matcher
artefact, as the run record says. Reproducibility is not this paper's problem.

Three statements in the manuscript are nonetheless false or unsupportable on their own
arithmetic. None needs an attack and none is affected by the inadmissibility above.

**4.1 "3.12 at the strictest" is wrong, and the abstract's framing survives only on a
reading the paper itself disavows.** Section 6.1 states the outcome as "6.50 at the
standard cut, 3.12 at the strictest". Section 5.2 prints 2.98 at the same h = 4 horizon on
the administrations-and-CVA subset and 2.63 on the leave-Amigo-out set; I reproduce
2.9751 and 2.6331. Section 6.1's sentence is false as written. The abstract's "least
favourable pre-specified robustness cut" is defensible only if "pre-specified" excludes the
revision round's sensitivity sets, and Section 4.4 states the operative rule as "the
programme's standing rule that the abstract quotes the least favourable reported cut",
which 3.12 is not. The abstract also prints 2.63 three sentences later, so the paper
contradicts its own characterisation inside its own abstract.

**4.2 "Both components carry independent signal" (5.3) is contradicted by the two
coefficients it cites.** scale and surge span the same model as z and scale, because
surge = z minus scale identically. Refitting in that basis myself: the conditional scale
odds ratio is 1.075 with a firm-clustered interval of 0.382 to 3.022, against joint
estimates I reproduce at 6.7899 and 6.3163 and case means I reproduce at +0.853 and
+0.2753. Once the current covariate is in the model, persistent scale adds about 7 per
cent to the odds with an interval covering 1.00. The sentence, and the portrait of "a firm
with persistently outsized complaint flow and an abnormal surge on top", are not supported
by the numbers printed beside them. This is algebra, not estimation, so it stands
independently of A7a's inadmissibility.

**4.3 The naming-floor parenthetical (5.4) is false for 30 per cent of its own events.**
"A final return of at least 1,000 received sits at or above twice the six-month naming
floor on any window" fails on twelve-month returns, whose floor is itself 1,000.
Recomputed: of the 50 restricted disappearance events, 35 sit on six-month windows and 15
on twelve-month windows.

**4.4 One documentation correction.** Section 5.3's heading and `RESULTS.md` record
Attack 2 as "survives" while its per-account limb has zero coverage on all twelve event
rows and all 83 exiter pre-exit rows (recomputed: 0 and 0). A limb with no coverage on any
treated unit cannot return OVERTURNED under any data-generating process. Under protocol v2
that is "not testable", not "survives". The manuscript prose is close to honest; the
heading and the verdict object are not.

---

## 5 Claim ledger

| Claim | Status | Basis |
|---|---|---|
| C1 least favourable cut is 3.12 (1.65 to 5.90) | UNTESTED, and its description withdrawn | A1 and A7a inadmissible; section 4.1 above is arithmetic |
| C2 headline odds ratio 6.50, AUC 0.85 | UNTESTED | A2, A3, A8 inadmissible; numbers reproduce exactly |
| C3 0.605 inversion; restricted 2.32 a lower bound | UNTESTED | A4 inadmissible (AR(1) returns a unit root, rho 0.9999) |
| C4 uphold divergence is the signature | UNTESTED | A5 inadmissible |
| C5 the headline is not book size | UNTESTED | A2, A3, A7a inadmissible; see section 3 |
| C6 decay not composition; peak at h = 1 | UNTESTED | A7b and A7c inadmissible |
| C7 lead of at least two years for every event | CERTIFIED | A6b admissible, recomputed minimum 25 months |
| C8 every manuscript number reproduces | UNTESTED as registered | A6a matcher control failed 7/10; adjudicator's own abstract sweep finds no unmatched literal |
| C9 panel construction is not load-bearing | UNTESTED | A8 both controls fail |

Withdrawn on direct arithmetic, outside the attack ledger: Section 6.1's "3.12 at the
strictest"; Section 5.3's "Both components carry independent signal" and the sentence it
supports; Section 5.4's "on any window" parenthetical.

One certified, eight untested, zero withdrawn by attack, three withdrawn by arithmetic.

---

## 6 What the failure pattern means here

The register is not the wave-3 register. Wave 3 and batch A failed because attacks could
not OVERTURN; nine of ten failures here are on CONTROL-T, attacks overturning claims true
by construction. At twelve events the registered thresholds sit inside the sampling noise
of the estimators they adjudicate: A1's enumerator returns a minimum below 3.12 on 200 of
200 panels built at a constant log odds ratio of 3.5, A3's true-by-construction panels put
36.5 per cent of unadjusted estimates at or below the registered SURVIVES boundary before
any cluster is entered, and A7c never survives its own true case. An attack that always
overturns certifies nothing, and none of these ten certifies anything.

That is a defect in the register, not a defence of the paper. The claims are unverified
either way, and the two computations that came closest to admissibility both point away
from the paper's reading.

The programme-level findings hold up here in one direction and not the other. UK-29 imports
nothing from `_shared-credit-data/` or `_shared-infrastructure/`, so the batch A propagation
channel is genuinely absent and the paper deserves the credit. The abstract-drift finding
recurs: as with UK-16, the characterisation that needed no attack to falsify is the one in
the abstract and the Discussion. And the red-team finding recurs: a three-referee round plus
an adversarial verifier moved no headline number here and left all three arithmetic errors
standing, exactly as section 4 of the batch A record predicts.

---

## 7 Verdict

**Still submission ready: no.** The manuscript cannot go to a journal unchanged. Three
sentences are false on the paper's own arithmetic, one of them the Discussion's summary of
what the paper establishes; eight of nine registered claims are unverified; and the paper's
central defence against the size confound has no admissible test behind it.

**Headline.** The abstract's numbers stand. The abstract's framing does not. Replace the
least-favourable sentence with:

> On the pre-specified timing ladder, measuring complaints four returns earlier, at least
> two years before the exit year for every event in that cut, the odds ratio falls to 3.12
> (Firth 3.01; 95 per cent interval 1.65 to 5.90; coefficient permutation p = 0.0015) and
> the ranking probability to 0.76 (921 of 1,216 pairs; event bootstrap interval 0.63 to
> 0.87; permutation p = 0.004); the least favourable cut reported anywhere in this paper is
> lower still, at 2.63 with the single most influential event deleted.

**Honest ladder.** Journal of Banking Regulation, with International Review of Financial
Analysis as the alternative. Below Journal of Banking and Finance. JBF is reachable only
with an admissible size-conditional test behind the headline, which does not exist today
and which A2 came one replicate from supplying against the paper.
