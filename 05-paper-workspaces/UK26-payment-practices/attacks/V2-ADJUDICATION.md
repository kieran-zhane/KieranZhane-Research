# UK-26 adjudication, protocol v2

Adjudicated 2026-08-07 against `attacks/ATTACK-REGISTER-V2.md` (unamended) and
`attacks/V2-RUN.md`, with an independent rebuild of every load-bearing figure from
`data/processed/*.parquet`. The adjudicator wrote neither the register nor the analysis and
did not import `code/common.py` for any statistic reported below: Wilson, Newcombe, the
matched-set build, the silence leg, the union-find group clustering and the exact power
calculations were all reimplemented from the manuscript's Methods.

Target journal on file: Journal of Financial Stability.

---

## 1. Admissibility: did both controls behave as registered?

| Attack | OVERTURNED control | SURVIVES control | Admissible |
|---|---|---|---|
| A1 abstract and response audit | 3 of 3 seeded corruptions caught and located | 0 findings on a regenerated abstract | YES |
| A2 minimum detectable effect | power 0.5274 at size 0.01 | power 0.8125 at MDE 0.70 | YES |
| A3 derived drift cut space | base cell moves only 30/55 to 32/55, Wilson lower 0.450, 4.0 per cent of primary cells clear one half | passes at 4.3 per cent, nominal | **NO** |
| A4 derived silence cut space | min pooled ratio 0.367, 632 cells cover 0 | min pooled ratio 1.916, no cell at p >= 0.01 | YES |
| A5 trait versus signal | trait world ratio 1.836 at p 0.0000 | signal world ratio -0.135 | YES |
| A6 nil-taper contrast | P(0 of 55) = 0.544 at control rate 0.011 | P = 0.00013 at control rate 0.15 | YES |
| A7 size and age comparator | not constructible: max unmatched ratio 1.311 over alpha 1.25 to 8.00, condition needs above 1.60 | passes, 1.722 against 1.735 | **NO** |
| A8 phrase leg | complexity world -0.0489, interval excludes 0 | independent world +0.0017, covers 0 | YES |
| A8 recovery leg | selective world returns WEAKENED, not OVERTURNED | passes | **NO** |

Three attacks are inadmissible and their claims are UNTESTED, which is not the same as
true. The analyst withheld all three results rather than reporting them, which is the
register's own instruction, and no control was altered after it failed. That handling is
correct and is recorded here as such.

One note on A6. The stated mechanism of its OVERTURNED control, setting the failed
nil-last count to 11 of 55, is inert: the attack's statistic, P(0 of 55) under the
matched-control rate, does not depend on the failed count. What actually discriminates the
control pair is the control rate, 0.011 against 0.15, and the attack is precisely a
question about the control rate. Both controls returned as registered, so A6 is admissible;
the register should record the discriminating dimension correctly.

## 2. Verdicts against the registered conditions

| Attack | Registered condition | Computed | Verdict |
|---|---|---|---|
| A1 | any abstract number off at claimed scope; the two 55-sets identical; reconciliation residual above 3; pool members absent from register above 0 | 0; not identical (intersection 48); residual 0 and 0; **509** | OVERTURNED on the scope phrase alone |
| A2 | exact two-sided power at 0.685, n = 55, below 0.80 | **0.7395**; group-block MDE 0.725 above the 0.71 weakening threshold | OVERTURNED |
| A3 | (a) any primary cell excludes one half, (b) any cell above 0.636, (c) derived count 4x reported and maximum cell unreported | inadmissible | UNTESTED |
| A4 | min pooled ratio below 1.30, or any cell's Newcombe covers 0, or any cell's p above 0.05 | min ratio 1.549 (does not fire); **7 cells cover 0**, **3 cells at p above 0.05** | OVERTURNED |
| A5 | difference at 1,098 days at least 0.50 of the difference at h = 0 with p below 0.01 | ratio **0.366**, p 0.1334, interval covers 0 | SURVIVES |
| A6 | P(0 of 55) under the matched-control rate above 0.05 | **0.564** mean, 0.477 pooled, 0.563 Poisson binomial | OVERTURNED |
| A7 | matched ratio below 1.30 while unmatched stays above 1.60 | inadmissible | UNTESTED |
| A8 phrase | phrase-share difference above 0.02 with interval excluding 0 | **+0.00062 (-0.00734 to +0.00235)** | SURVIVES |
| A8 recovery | augmented ratio below 1.30, or recovered share differs by more than 0.15 | inadmissible | UNTESTED |

## 3. What the adjudicator recomputed

Rebuilt independently from `ppr_panel.parquet` and `firms.parquet`, and reproduced exactly:

- Pools: 10,080 pre-repair, 9,888 repaired, 9,379 dissolved-excluded; **509 repaired-pool
  members absent from the 2026-07 register**. D4 confirmed without reference to the run.
- Drift: 30/55 = 0.5455, Wilson 0.4152 to 0.6697, exact p 0.5901; late share 28/55 = 0.5091.
- Group clustering: 69 events to **56 groups**, 7 multi-entity, from the three union rules.
- Silence, entity: 37/68 = 0.5441, control mean 0.2596, pooled 0.2777 (46,823 of 168,596),
  expected 17.65, ratios 2.096 and 1.959, Newcombe +0.2664 (+0.1488 to +0.3792).
- Silence, group: **28/55 = 0.5091, pooled 0.2729, ratio 1.8655, +0.2362 (+0.1078 to
  +0.3634), simulation p 0.0000.** The abstract's headline reproduces to four places.
- Other silence cuts: second-stage excluded 31/59 ratios 2.036 and 1.920; 30-day shift 37/68
  ratio 2.122 on the mean; tenure at least four 26/54 = 0.4815 ratios 2.601 and 2.498;
  pool D ratios 2.177 and 2.172.
- Exact power: n = 55 rejection region k <= 19 or k >= 36, size 0.0300, power at 0.685
  **0.7395**, 80 per cent MDE **0.6975**; n = 49 power at 0.695 0.7882, MDE 0.6980.
- All five A4 firing cells reproduce cell for cell, including the two on the repaired pools.
- A5 horizon profile: h = 0 gives 28/55 and +0.2362; h = 549 gives 19/50 and +0.1903;
  h = 1,098 gives 7/38, pooled 0.0978, +0.0864 (-0.0056 to +0.2364), p 0.1334.
- Manuscript arithmetic, checked independently of any attack: all 14 Table 1 rows, all four
  Table 2 level rows (36/55, 35/55, 40/55, 36/55 with medians 41.0/35.0, 43.0/36.0,
  40.0/20.0, 37.5/26.0), both McNemar exact p-values (0.0290 and 0.1796), the gap anatomy
  (median 15.1 months, quartiles 4.8 and 33.5, maximum 71.6, 38 of 69 above 365 days), the
  staleness terciles, the base rate 0.680 per cent, the implied PPV 1.41 per cent, the
  construction over-representation 4.04x, and the panel-hygiene counts (101,635 valid,
  15,871 nil, 8,103 contradictory, 7,768 of 7,768, lag 29 days, cadence 98.8 per cent,
  register match 94.8 per cent, 237 insolvency-adjacent, 532 absent).

**Nothing failed to reproduce.** On the evidence of this rebuild the paper does not have
UK-16's disease anywhere, including in the two tables the register did not check. This
is the cleanest arithmetic surface the v2 gate has seen.

### Three defects the adjudicator found that the run did not report

1. `attacks/V2-RUN.md` section 5 says "every one of the **ten** firing cells". There are
   **seven** distinct firing cells: the three at simulation p above 0.05 are a subset of the
   seven whose Newcombe interval covers zero. `results/v2_results.json` is correct; the run
   document double-counts. The verdict is unaffected.
2. The same paragraph presents "the least favourable is 17/47 ... simulation p 0.0238"
   inside the sentence about firing cells. That cell does not fire: its interval is +0.006
   to +0.271 and its p is below 0.05. It is the minimum-ratio cell, not a firing cell.
3. Five of the seven firing cells sit on `poolA_prerepair`, the pool the paper repaired
   because it held five in-window ISG failures. Two do not, and both are 10/37 with a
   Newcombe lower bound of **-0.0008**. So A4's OVERTURNED verdict does not depend on the
   defective pool, but on the repaired pool it turns on one cell clearing zero by eight ten
   thousandths. The superlative fails; it fails narrowly, in one corner of the space, at a
   548-day window with a 30-day event shift on sector-matched events only.

## 4. Claim ledger

**CERTIFIED (7).** Every abstract number and all 14 table rows reproduce at the scope
claimed. The two sets of 55 are distinct objects (intersection 48) and the twin
"28/55, 0.509, 0.381 to 0.636" rows are distinct statistics, not a variable collision. The
register reconciliation closes with residual 0 on both identities. The group-level silence
point estimate and its interval. Silence is a pre-failure signal and not a chronic filing
trait: the difference at three years is 0.366 of the difference at the event with p 0.1334
and an interval covering zero. The event set is not selectively detected by notice
complexity, and only 4.5 per cent of bounded administration and winding-up notices lack a
company number against 34.4 per cent artefact-wide. The pipeline reproduces cell for cell,
16 of 16 drift and 6 of 6 silence, on an independent rebuild.

**UNTESTED (3).** The drift cut space, hence "nine pre-specified cuts span 0.509 to 0.564",
"its eight variants span 0.510 to 0.545", "the least favourable cut in the paper is 0.636"
and the conclusion's "survives every cut on the primary metric". The comparator itself:
whether the pooled 0.273 and the 0.260 false-positive rate survive matching on size and
age, which is the first question a financial-stability referee will ask, because silence is
mechanically produced by shrinking below the statutory thresholds. Whether the 56 groups
are a biased sample of group failures under name-based recovery.

**WITHDRAWN (6).** "Purged of every identifiable within-window failure". "The design
detects a true share of 0.685 at 80 per cent power" and section 5.1's "0.5 and 0.68 remain
unexcluded". "The least favourable defensible cut". "Failing reporters never taper through
nil returns (0 of 55): they stop outright" as a distinguishing behaviour of failing firms.
Section 6.2's "entity-level 1.96 to 2.18". The response document's "twelve cuts spanning
0.510 to 0.564".

## 5. The headline

**The headline survives, weakened in one word.** The phenomenon is real, the numbers are
exact, it is a pre-failure signal rather than a trait, and the event set that carries it is
not selectively detected. What fails is the superlative. The abstract should carry:

> Under one event per corporate group, 28 of 55 failed groups (0.509) filed nothing in the
> year before their first event against a pooled matched-control silence rate of 0.273: a
> risk ratio of 1.87, difference +0.236 (+0.108 to +0.363), with 0 of 10,000 seeded draws
> reaching the observed count; across a derived 648-cell cut space the pooled ratio runs
> 1.55 to 2.94, and seven cells, all sector-matched events at a 548-day silence window,
> carry difference intervals covering zero.

## 6. Required changes

1. `manuscript/MANUSCRIPT.md` and `manuscript/UK26.docx`, abstract: replace "purged of
   every identifiable within-window failure" with the purge's actual reach, the bounded
   Gazette record plus an insolvency-adjacent register status at 2026-07. State that 509
   pool members are absent from that snapshot and that a within-window failure which
   completed and was struck off is invisible to both screens.
2. Same files, abstract, section 4.3 and section 5.1: the power sentence. Exact two-sided
   power at 0.685 is 0.7395; the exact 80 per cent MDE is 0.697 at n = 55 and 0.698 at
   n = 49, and 0.725 under a seeded group-block permutation over 49 blocks. Section 5.1's
   unexcluded range becomes 0.5 to 0.70, or 0.725 respecting group blocks.
3. Same files, abstract: delete "the least favourable defensible cut" and carry the derived
   range as in section 5 above.
4. Same files, abstract and section 7: withdraw the nil-taper claim as a distinguishing
   behaviour. P(0 of 55) is 0.564 under the matched-control rate, the Newcombe difference
   is -0.013 (-0.014 to +0.052), and the control rate would have to exceed 0.053 for zero
   to be surprising. Section 5.5 already states this correctly; the abstract and conclusion
   must be brought to it.
5. Same files, section 6.2: "entity-level 1.96 to 2.18" mixes a pooled lower endpoint with
   a mean-rate upper endpoint. Report pooled 1.92 to 2.17 and mean-rate 2.04 to 2.18
   separately, as the abstract already does.
6. `manuscript/response-to-reviewers.md` section 6: "twelve cuts spanning 0.510 to 0.564".
   The primary-metric cuts number eight and span 0.510 to 0.545; 0.564 is the
   active-controls late share, a secondary-metric figure. This is the UK-16 signature in the
   document that goes to the editor.
7. Same files, sections 6.2 and 7: disclose the scale dependence. The difference decays from
   +0.236 at the event to +0.086 three years out, but the pooled ratio is flat, 1.87 against
   1.88, because the control silence rate falls from 0.273 to 0.098. "Nearly twice as likely"
   is true three years before failure too and does not by itself carry the temporal claim.
8. Same files, sections 6.2 and 6.4: record that the comparator is untested against size and
   age, rather than leaving the reader to infer it was defended.
9. `code/9v_visual_abstract.py` and `figures/visual_abstract.png`: panel A's title "on every
   cut" and the caption's "the abstract quotes the least favourable cut on every claim"
   carry the withdrawn superlative and must be regenerated.
10. `attacks/V2-RUN.md` section 5: correct "ten firing cells" to seven and separate the
    minimum-ratio cell from the firing set.

## 7. Verdict and ladder

**Still submission ready: NO.** Four abstract sentences, one conclusion clause, one
discussion range, one response-document range and the visual abstract must change. None of
those is a data error and none touches the central number, which is a materially better
position than any of batch A's nine, but the manuscript cannot go into a portal as written.

**Honest ladder.** British Accounting Review after the ten repairs, with International
Review of Financial Analysis as the floor. This is **below** the Journal of Financial
Stability target on file. The reason is not the arithmetic, which is clean, and not the
silence finding, which survives two admissible attacks; it is that the comparator carrying
the headline is UNTESTED. A financial-stability referee will ask within a page whether
silence is distress or shrinkage below the statutory size thresholds, and the paper
currently concedes the interpretive point without testing the comparator. Journal of
Financial Stability becomes defensible again if the ADVERSARY re-registers A7 with a
constructible OVERTURNED control, calibrated to the observed unmatched ratio rather than to
the marginal rate, and the size-and-age-matched ratio returns at or above 0.90 of the
unmatched ratio on the same events. That is one attack, not a rebuild.

**Also worth re-registering,** in this order: A3 with the shift calibrated to a stated
number of flips rather than to +12.0 units, since the drift cut space is the paper's second
contribution and is currently untested over 1,152 cells against 14 reported; and the A8
recovery leg with an OVERTURNED control strong enough to move the augmented ratio, not only
the recovered share.
