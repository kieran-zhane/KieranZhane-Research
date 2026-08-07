# Batch B reverification to protocol v2

Recorded 2026-08-07. Nine papers recorded as submission ready, reverified to
`ADVERSARIAL-PROTOCOL-V2.md`. Companion to `V1-REVERIFY-BATCH-A.md`.

## The result

Nine of nine return ready = false. But three keep their target rung after repair, where batch A kept
none, and those three need only sentence-level work. Across 126 claims: 39 certified, 38 untested,
49 withdrawn. Eighty-three changes.

## 1. The nine

Verdict: not ready, all nine. Counts: certified/untested/withdrawn.

| Paper | Changes | Headline status | Honest ladder | Counts |
|---|---|---|---|---|
| UK-1a registered office | 11 | Stands, and stronger than written | Data and Policy, unchanged | 6/3/4 |
| UK-2 supplier failure | 8 | Central clause certified, HR 2.73 | Energy Policy, unchanged | 4/5/6 |
| UK-7 renewables SPV credit | 8 | A factor of two out: 80.96 m, not 40.5 m | Below target on a unit error | 3/1/6 |
| UK-8 scenario backtest | 11 | Fails; the pooled negative is an artefact | J Banking Regulation. Below JFS | 7/4/9 |
| UK-11 retrofit resilience | 9 | Numbers exact; two abstract clauses false | Ecological Economics, unchanged | 1/5/3 |
| UK-18 petitioning creditors | 10 | Measurement holds; four superlatives false | JOS or IIR. Below JFS | 3/2/6 |
| UK-20 biodiversity market | 8 | Number survives, label does not | Land Use Policy. Below Ecol Economics | 7/7/6 |
| UK-26 payment practices | 10 | Survives, weakened in one word | British Accounting Review. Below JFS | 7/3/6 |
| UK-29 complaints, lender exit | 8 | Numbers yes, framing no | J Banking Regulation. Below JBF | 1/8/3 |

UK-11's three withdrawals are one adjudicated overturn plus two abstract clauses failing with no
attack; UK-7's six are four overturns and two restatements.

## 2. What must change

**UK-1a.** Four abstract sentences in `manuscript/MANUSCRIPT.md`. Sentence 2: a naive join can
produce a wrong-signed effect a standard pipeline reports as overwhelmingly significant. Sentence 4:
the band A to F gradient is monotone in the endpoints, not every interior step. Sentences 6 and 7
drop the insolvency-practitioner label and the migration direction.

**UK-2.** Three abstract clauses in `manuscript/MANUSCRIPT.md`: robustness as "above 1.6 under every
contiguous three-to-eight-quarter deletion containing 2021 Q4, though 7 of 33 leave it
insignificant"; the null as 0.90 (0.51 to 1.57), minimum detectable hazard ratio 2.98; the frailty
covariate recorded as a deterministic function of the supplier count with no cohort content.

**UK-7.** `code/02_clean.py` line 167 halves an already-energy B1610 field. The premium is 80.96 m:
correct the abstract, highlights, Tables 2 and A3, Figure 6, sections 6.1 and 7.3, the conclusion.
Withdraw "declined its contract", date "has never activated", make "never once triggered"
series-specific, delete the 98 and 81 per cent shares, drop the traceability sentence.
`manuscript/UK07.docx` carries `40.5` thirteen times and must be rebuilt.

**UK-8.** Withdraw "not positively informative" and "every point estimate is negative" from five
files including `MANUSCRIPT.md`, `UK08.docx` and `response-to-reviewers.md`; the paper's own outputs
hold eight positive rho. Print the three risk-channel classes, inside each of which the ranking is
exactly right. Delete the section 7.1 envelope, stop calling asymptotic p-values exact.

**UK-11.** Not one is a data error. "Recovers a true effect of conventional magnitude" is false:
section 6.2 records the imposed value as 1.0 against a conventional 1.759. "All but a sixth" is a
fifth. `f` is unpublished, so the band is not calibrated from published inputs. Withdraw
"infeasible as treatment effects", 27 instances in six files.

**UK-18.** Five overturned limbs in `MANUSCRIPT.md`: the 44.6 floor is 41.75, "every rebasing raises
it" fails on 31 of 81 bases, "at most 6.1 per cent" is 6.93, the 14,128-order census recalls 0.8009,
HMRC dominance falls to 0.9333. Plus the undisclosed defect: the order census holds zero Scottish
numbers against 4,578 official, so the 60.6 per cent conversion arm is 64.3 on England and Wales.

**UK-20.** The abstract must carry H = 0.887 as a credited-unit-weighted mean buyer-varying
multiplier, not a spatial one, and state that 50 of 207 multi-buyer parcels holding 0.4961 of 839.60
credited units admit no buyer-invariant density, one free temporal factor absorbing seventy per cent
of that. The 14.2 per cent rests on the untested 0.906 cut.

**UK-26.** Ten repairs in `MANUSCRIPT.md` and `UK26.docx`: the purge's actual reach (509 pool members
absent from the 2026-07 register), exact power 0.7395 not 0.80 at 0.685, deletion of "the least
favourable defensible cut", withdrawal of the nil-taper claim, and `response-to-reviewers.md`'s
"twelve cuts spanning 0.510 to 0.564". Disclose the untested comparator.

**UK-29.** The abstract calls 3.12 the least favourable cut while the paper reports 2.98 and 2.63 at
the same horizon, and section 6.1's "3.12 at the strictest" is false. Name 2.63, the
single-event-deletion figure, as the floor.

## 3. Shared infrastructure

One defect propagates, verified not inferred. Exposure is narrower than the Freddie backbone's:
UK-2, UK-7, UK-8, UK-20 and UK-29 read nothing from `_shared-infrastructure/`.

**Channel one, the Gazette notice-code list.** `_shared-infrastructure/code/gazette_pull.py` pulls
four category codes into `data/processed/gazette_events_sample.parquet`. Three carry Scottish company
numbers at plausible rates: 164 of 4,326 administrator appointments, 750 of 21,315 and 655 of 2,768
on the two CVL codes. Code 2452, winding-up orders, carries **zero SC numbers out of 8,124**, while
carrying 64 Northern Irish; Scotland is 278,480 of 5,734,779 on the register. Scottish compulsory
liquidation is gazetted under a notice type the list does not reach, and the three healthy codes are
what make the artefact look complete. Four papers read the 2452
slice: UK-18 (`code/10_build_panel.py`, plus its own `01_pull_gazette.py`, which repeats the choice),
UK-1a (`code/v2/a7_gazette_format.py`), UK-26 (`code/v2/09_A8_detection.py`) and UK-10
(`code/03_build_benchmark.py`). Only UK-18 found it.

**Channel two, the register snapshot, untested everywhere.** `companies_basic.parquet` is one
live-register snapshot at 2026-07-01, so struck-off companies are absent and every screen on it is
right-censored. UK-26 measured this at 509 missing pool members and did not correct for it. UK-1a
builds its entire artefact on the same snapshot via `code/02_match.py`, and UK-18 scores two attacks
off it, in `code/v2/a3_recall.py` and `code/v2/a5_lender.py`: the shared object inside the attack
meant to test it. UK-22 and UK-21 sit on it outside this batch. Separately, UK-8 found
`results/v2_results.json` overwritten by a UK-7 process: check every results object's `paper` field
before adjudicating.

## 4. The consolidated eighteen

Across both batches: 266 claims, **87 certified (32.7 per cent), 82 untested (30.8 per cent),
97 withdrawn (36.5 per cent), 164 required changes**.

**How many of the eighteen can be submitted unchanged? Zero.** Batch A dropped seven ladders of nine,
batch B six, with three papers keeping their rung.

**Which repairs are cheapest by claims needing change?** By raw count UK-2, UK-7, UK-20 and UK-29 tie
at eight, but count alone cannot separate a sentence from a refit. Ranked also by whether the change
needs new estimation, the cheapest three are **UK-2 (8, all restatements of results already computed),
UK-1a (11, sentence-level plus three robustness results the workspace holds) and UK-11 (9, two of them
code fixes that move nothing)**. Those are exactly the three whose ladder holds; batch A's UK-17 and
UK-M2 follow. The expensive ones are UK-20 (a joint refit), UK-8 (a reframing) and UK-18 (a
27.4-hour full-text fetch).

**Does a defect signature recur often enough to be a property of the method? Yes, and it is the
finding.** The signature is the star-shaped envelope: robustness is explored one dimension at a time
from a chosen base cell, and the extremes of that star are published as bounds over the product
space. Wherever an adversary derived the product space programmatically, the true extreme lay outside
the published range, and in the unfavourable direction every time. UK-8's "-0.04 to -0.71" against a
product space of -0.857 to +0.250 with 30 positive cells. UK-18's 44.6 floor at 41.75. UK-26's 648
cells against 14 reported. UK-11's 688-point space, 16.7 per cent of it below the quoted floor.
UK-7's 513-cell space against a published 98 and 81 per cent. UK-29's "strictest" 3.12 against its own
2.63. Batch A carries eight more. That is **seventeen of eighteen**, UK-M3 excepted because its
failure is causal attribution rather than a bound: not bad luck eighteen times, one method applied
eighteen times.

A second signature shares the root. Thresholds are registered before the cut space is derived, so 82
of 266 claims have no admissible test, and the failures run one way: OVERTURNED is set at a value the
space cannot produce. UK-11's A5 asks for falls above 1,000 per cent on a grid topping at 505.2;
UK-26's A7 needs a ratio above 1.60 where the maximum is 1.311. Both signatures dissolve under one
change: derive the space first, set thresholds against its realised range, and quote the derived
extreme or quote no superlative.

Say the clean part plainly: after twenty-eight failures it is the more surprising half. **The
arithmetic is right almost everywhere.** UK-11 reproduces exactly against an independent rebuild from
raw workbooks; UK-8 reconciles to official statistics to the last digit; UK-26 had nothing fail
across 14 table rows; UK-18's petition census passes external recall at 0.9688 where UK-33 failed at
0.60. Ninety-seven withdrawals, and with one exception every one is a quantifier, a label or a
superlative rather than a computation. The exception is UK-7's `quantity / 2`, from the one quantity
measured once, sensitivity-tested only in directions that raised it, and never compared against
anything outside its own pipeline. The code is sound. The sentences laid over it are not.

**UK-11 specifically: does no falsified contribution and no wrong headline number make it
submittable? No.** It makes it the cheapest repair in the programme, a different thing. Six of its
seven attacks are inadmissible, so it is not a tested paper, it is an untested one with clean
arithmetic. And its two failing clauses were found by reading the abstract against section 6.2 of its
own manuscript, with no attack at all: any referee reading both sees the abstract claim conventional
magnitude where 6.2 records 1.0 against 1.759.

## 5. What to do now

Zero submitted, zero published, first decisions six to eighteen months out, and Exeter's route
requires published works. The binding constraint is elapsed time from submission, so sequence by
repair cost and by whether the ladder holds, not by which paper is best.

**Repair UK-2 first.** Eight changes, all restatements of computed results, no new estimation, ladder
holds at Energy Policy. Its certified core survives referees: the hazard tracks the margin and not
the price level, HR 2.73 per 500 GBP/yr, the margin beating every pure price-level covariate by 18.2
to 27.9 AIC in all eight derived cells. One caveat to settle this week: the frailty section needs a
covariate with real cohort content or it must go, and going costs the paper its resolution of the
2022 puzzle. If that rebuild is slow, send it to Utilities Policy.

**Then UK-1a, then UK-11.** Those three are the only papers in eighteen keeping their target rung,
and all three are sentence-level work. All three into portals this month, then batch A's UK-17 and
UK-M2. Do not open UK-20, UK-8 or UK-18 yet; each needs new estimation before its first sentence.

**Do one thing before any repair.** Write the derived-cut-space script into each paper as part of its
repair, not after: it removes the defect class behind seventeen of eighteen failures, and costs a day
now against a rejection later. Amend the protocol so no threshold precedes its space.

**Two infrastructure jobs, done once.** Fix the notice-code list in `gazette_pull.py` so the 2452
slice reaches Scottish winding-up, and hand the result to UK-1a, UK-18, UK-26 and UK-10. Then
test the snapshot survivorship channel once, on UK-26's 509 missing members, and carry the answer to
UK-1a, UK-18, UK-22 and UK-21.

Keep batch A's last instruction: nothing is submission ready until it passes a v2 pass.
