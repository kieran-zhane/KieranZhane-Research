# UK-20 v2 adjudication

Recorded 2026-08-07 by the ADJUDICATOR, who wrote neither `ATTACK-REGISTER-V2.md` nor
`V2-RUN.md` nor any analysis in `code/`. Read against `ADVERSARIAL-PROTOCOL-V2.md` and
`V1-REVERIFY-BATCH-A.md`. Target journal Ecological Economics.

Sources read from disk: `attacks/ATTACK-REGISTER-V2.md`, `results/v2_results.json`,
`attacks/V2-RUN.md`, `manuscript/MANUSCRIPT.md`, `results/ladder*.json`, `code/v2/_a*.json`,
`code/09_ladder_attack.py`, `code/v2/08_a6.py`, `code/v2/03_a1.py`,
`code/v2/build_synth.py`, `data/raw/bng_sites_full.json`.

Recomputation scripts written by the ADJUDICATOR and run in the shared venv at SEED = 0:
`adj_a1.py` (A1 from raw, own sweep line), `adj_a1_controls.py` (own synthetic controls),
`adj_a6.py` (A6 post-stratification and its control), `adj_arith.py` (36 manuscript
relations). Held in the session scratchpad; every number below is reproduced in this file.

---

## 1. Verdicts

| attack | control OVERTURNED | control SURVIVES | admissible | verdict |
|---|---|---|---|---|
| A1 identifying assumption within parcel | 0.9138 >= 0.2500 PASS | 0.0000 and 0.0000 PASS | yes | **OVERTURNED** |
| A2 estimand grid, stated range | PASS | FAIL | no | UNTESTED |
| A2 estimand grid, tie-break spread | PASS | FAIL | no | UNTESTED |
| A3 in-district falsification | FAIL 0.3557 | PASS | no | UNTESTED, T5 exonerated |
| A4 argmax uniqueness | PASS | FAIL margin 0.0091 | no | UNTESTED |
| A4 fourth-rung necessity | PASS | FAIL | no | UNTESTED |
| A4 named ratios 0.87 and 0.91 | control-free grid fact | | yes | **OVERTURNED** |
| A5 geography-imputed cut | PASS | FAIL 0.0448 | no | UNTESTED |
| A6 decomposition limb | PASS 100.00 per cent | PASS 6.73 per cent | yes | **SURVIVES** |
| A6 post-stratification limb | **FAIL, H move 0.000000** | PASS | **no** | **UNTESTED** |

One certified survival, two overturned claims, seven untested. The ADJUDICATOR departs from
the ANALYST on A6 and the reason is section 3.

## 2. A1 recomputed from the raw register, and confirmed

Rebuilt independently from `data/raw/bng_sites_full.json` with a fresh sweep line, no import
of `lib_ladder` or `build_synth`. The paper's own sample definition reproduces exactly: 1,457
single-parcel allocations, 403 parcels, 207 with two or more buyers, 839.60 credited units.
The parcel key makes no difference; keying on `habitatReference` alone and on (site,
`habitatReference`) give identical counts.

| statistic | ADJUDICATOR | ANALYST | overturn threshold |
|---|---:|---:|---:|
| (a) multi-buyer parcels with no feasible statutory density | 0.2415 (50) | 0.2415 | |
| (b) credited-unit share held by those parcels | **0.4961** | 0.4961 | 0.2500 |
| (c) credited-unit share the best single density must drop | **0.1243** | 0.1243 | 0.1000 |
| (b) after one free temporal factor 0.965^k | 0.1531 | 0.1531 | |
| (c) after one free temporal factor 0.965^k | 0.0354 | 0.0354 | |

Both statistics breach. **OVERTURNED.**

The controls were rebuilt independently as well, on the ADJUDICATOR's own synthetic register
and the ADJUDICATOR's own sweep. On a register generated as u = round(m g h, 2) with the
spatial rung the only buyer-varying term, the attack returns infeasible 0.0000 and dropped
0.0000. On the same register with a temporal factor 0.965^k, k drawn from {0..4}, it returns
0.9040. The attack is capable of both answers and A1 is admissible.

The substance is the second row of the temporal computation. Half the credited units in
multi-buyer parcels sit in parcels that the spatial-only model cannot fit at the register's
own printed precision, and one column of the statutory workbook absorbs about seventy per
cent of that infeasibility. The estimator's resolution criterion is consistency with a rung,
so those allocations leave the sample as "off ladder" rather than entering it as evidence
against the assumption. The 298 allocations in `ladder.json` under `unresolved_reasons` are
the identifying assumption's falsifying evidence filed as missing data.

## 3. A6 is not OVERTURNED. The verdict rests on a control that is an identity

This is the ADJUDICATOR's substantive correction and it goes in the paper's favour.

A6 has two limbs and the registered OVERTURNED control carries a condition for each: the
decomposition must attribute at or above 100 per cent of the resolution gap to the between
component **and** the reweighted H must move by at least 0.0243. Both on one construction.

The registered cell set for the post-stratification is the eight-class RUC21 one. The register
says "rural-urban class of gain-site district times rural-urban class of permitting district
times responsible-body decile", and `code/v2/08_a6.py`'s own docstring reads it as
"RUC21 class ... x RUC21 class ... x responsible-body decile", which is `CELLS`, the fine set.
That is the set on which the real verdict fires, at H reweighted 0.9070.

On that set the registered OVERTURNED control moves H by **exactly zero**:

```
REGISTERED OVERTURNED CONTROL (resolution deterministic in dest_ruc_cd)
  fine (registered cells)     H_unw 0.830093  H_rew 0.830093  move +0.000000  max|weight-1| 0.00e+00
  coarse (unregistered)       H_unw 0.830093  H_rew 0.879247  move +0.049154  max|weight-1| 1.36e+01
```

Not a near miss. Every post-stratification weight is exactly 1.0, and it must be: if the
resolution indicator is a deterministic function of `dest_ruc_cd` and `dest_ruc_cd` is inside
the cell key, then every cell that appears in the resolved sample is fully resolved, the
register target equals the resolved source, and the reweighting is the identity map. No run of
this control could ever have returned a non-zero move. It is the v2 signature exactly: an
attack limb whose false-by-construction case cannot produce the answer it is said to test for.

The reported PASS comes from line 235 of `code/v2/08_a6.py`:

```python
ok_false = (cFa["between_max_pct"] >= 100.0 and cFb["H_move_max"] >= 0.0243)
```

`cFa` is the registered construction and supplies the between arm at 100.00 per cent. `cFb` is
a second, unregistered construction added by the ANALYST and supplies the H-move arm. Neither
construction satisfies both registered conditions: `cFa` gives between 100.00 and a fine-cell
move of 0.0000; `cFb` gives a fine-cell move of 0.0358 and between 72.70, below the required
100. `H_move_max` compounds this by taking the maximum across the two cell sets as well, so
the H-move arm is met on the coarse cells while the verdict is taken on the fine ones.

`V2-RUN.md`'s statement that "the registered single construction satisfies both registered
conditions on its own (between 100.00 per cent, H move 0.0492)" is true only if the H move is
read off the coarse cells, which are not the cells that produce the verdict.

Adjudication, limb by limb.

- **Decomposition limb: admissible and SURVIVES.** OVERTURNED control 100.00 per cent,
  SURVIVES control 6.73 per cent, both from the registered constructions, both live. Real
  register: between 2.65 per cent [1.08, 15.06] on the gain-site district and 5.01 per cent
  [3.16, 16.27] on the permitting district, against a 50 per cent weakening threshold and a
  100 per cent overturn threshold. Section 5.9's claim that the spatial-multiplier design
  escapes the mechanism that killed the deprivation design is **certified**.
- **Post-stratification limb: inadmissible, claim UNTESTED.** The 0.9070 cannot support a
  verdict. For the record it was recomputed independently at 0.907026, which is 0.001026 above
  the 0.906 range top and 0.000826 above the imputed cut's 0.9062; the coarse-cell variant is
  0.900553 and sits inside the range. Neither figure is evidence of anything until a control
  exists that can move the statistic when composition really does drive H.

## 4. A4's named-ratio limb, verified

Enumerated from `code/09_ladder_attack.py` lines 139 to 143 rather than from the manuscript.
The grid is the Cartesian product of x in {0.95, 0.90, 0.85, 0.80, 0.75, 0.70, 0.65, 0.60} and
y in {0.65, 0.60, 0.55, 0.50, 0.45, 0.40, 0.35} restricted to y < x. That is **53 ordered
pairs over 13 distinct values, every one a multiple of 0.05**, matching the manuscript's stated
53. Neither 0.8696 nor 0.9091 is in it. The register's condition is a fact about the grid and
not a matter of degree, and the fact holds. Section 5.2's "nothing near 0.87 or 0.91, which is
where a buyer-varying strategic significance multiplier would have shown up, comes close"
describes a grid that never contained 0.87 or 0.91. **OVERTURNED.**

Whether a strategic-significance ladder would in fact have lost is a separate question and is
untested, because A4's SURVIVES control failed. It failed on the register's own enlargement:
0.752 entered the candidate set, so a register generated from the true statutory ladder returns
argmax (0.75, 0.50) at 1.0000 with runner-up (0.752, 0.50) at 0.9909, a margin of 0.0091
against a required 0.0200. The margin condition was unsatisfiable by a true ladder. The
ADVERSARY's threshold, not the paper, is what broke here, and the repair is to raise the
required separation or to coarsen the candidate set.

## 5. T5 is exonerated, and the register's audit was wrong on it

The register's most serious audit finding was that the in-district falsification is close to an
algebraic identity. A3's OVERTURNED control tested it and it is not. Planting a true 0.50 on
every in-district allocation, the test detects it on 85.0 per cent of the 267 level-identified
in-district allocations and returns the alleged false pass only on the 121 level-unidentified
ones, at 0.8099. Agreement overall is 0.3557 against a required 0.9500, so the control fails and
A3 is inadmissible, exactly as the register pre-registered: "if instead the test correctly
returns near zero, A3 is inadmissible and T5 is exonerated, which is a real and reportable
outcome." The claim stays UNTESTED because the real-data partition was never run, but the
allegation against it is withdrawn.

## 6. The manuscript's own arithmetic, checked independently of any attack

Thirty-six relations closed by hand against `results/ladder*.json` and the raw register.
Thirty-five exact. This is a genuinely clean result and it is worth saying so: there is no
UK-16 style drift between the abstract and the results objects.

Verified: Table 2 sums to 1,325.80 and yields H = 0.887210; 39.1 per cent of allocations and
32.7 per cent of units discounted; gain-site value conveyed 1,580.1167; P = 1.191821; W =
254.3167 and 16.09 per cent of conveyed; 1/H = 1.1271; 0.2192 hectares per credited unit and a
55.75 hectare wedge; unresolved 1,398.92 at 51.34 per cent; assumption-free bounds 0.6884 and
0.9451; premium bounds 9.33 and 60.68 per cent; imputed cut covering 98.31 per cent; 14.17,
19.18 and 28.41 per cent over-delivery; within-parcel H 0.834288; Table 5 at n = 1,644,
concordance 0.733577, chance agreement 0.414291 and Cohen's kappa 0.545124; Table 5's three row
means at 0.6688, 0.8333 and 0.9647; Table 6 summing to 1,644.

Two items to record.

1. **Not a defect.** Table 2's hectare column sums to 290.62 against 290.61 in Section 5.1.
   `ladder_supporting.json` holds 290.611; the table's components are rounded singly.
2. **A defect, and A0 could not see it.** Section 3.2 states "there are 4,969 improvement area
   parcels, of which 994 have at least one buyer". Recomputed from the raw register, 994 is the
   count over all three modules, whose denominator is 6,482 and which Section 5.7 uses
   correctly. Of the 4,969 improvement **area** parcels, **813** have at least one buyer. Both
   tokens appear in the results objects, so a token-level check passes; the stated relation is
   wrong. This is the UK-16 lesson in miniature and it needed no attack to find.

## 7. Inherited exposure

Checked, not assumed. `grep -l` over `code/*.py` for `_shared` and `sys.path` returns nothing;
the only v2 hit is the venv path string in `10_assemble.py`. UK-20 imports no cross-paper code,
so the batch A propagation channel, in which `assign_regime(orig_year)` made every regime
boundary also a vintage displacement across UK-M1 to UK-M4, has no analogue here. The internal
`03_build_panel.py` geography is load bearing three times as the register says, and A5 was the
attack written to test whether its acknowledged generosity manufactures the 0.906 cut. A5 is
inadmissible, so that exposure is open.

Batch A's red-team finding is confirmed again. Of the paper's nine v1 tests, the four the
ADVERSARY judged honest (T1, T4, T7, T8) are pointed at quantities the abstract does not
depend on, and the one that carried the abstract's identification (T9, never written) is the
one that has now failed.

## 8. What the paper may and may not say

**Certified.** The headline arithmetic and the wedge decomposition; the reproduction of all
fourteen keys of `ladder.json` on a second implementation; Table 5's concordance and kappa;
Section 5.7's ledger counts, 994 of 6,482 improvement parcels with a buyer and 5,488 without,
both recomputed from raw; and Section 5.9's composition-immunity claim, now backed by two live
controls.

**Untested.** The 0.834 to 0.906 range; H = 0.887 as a property of the market rather than of
the estimator's tie-break; the 99.2 per cent in-district agreement as independent validation;
argmax uniqueness over a derived candidate space; rung necessity; the 0.906 cut and the 14.2
per cent; and the composition-reweighted 0.9070.

**Withdrawn.** The abstract's identifying-assumption sentence; Section 5.3's "It is the spatial
multiplier"; the word "spatial" on H throughout; Section 5.2's "nothing near 0.87 or 0.91 comes
close"; and Section 3.2's 994 against the 4,969 area-parcel denominator.

## 9. Required changes

1. `manuscript/MANUSCRIPT.md`, abstract. Withdraw "because a fixed gain-site parcel has one
   buyer-invariant unit density, the ratio of credited units per conveyed hectare across two
   buyers of the same parcel is the ratio of their multipliers", and relabel H. The sentence to
   carry instead: "The realised market runs at a credited-unit-weighted mean buyer-varying
   multiplier of H = 0.887 (95 per cent interval 0.838 to 0.931) on the trades the register's
   arithmetic can pin, but the recovery does not separate the statutory spatial multiplier from
   the statutory temporal one: 49.6 per cent of the credited units in the 207 multi-buyer
   parcels sit in 50 parcels that no single buyer-invariant density can place on the spatial
   rungs at the register's own printed precision, and one free temporal factor of 0.965 to the
   power k absorbs about seventy per cent of that infeasibility."
2. `manuscript/MANUSCRIPT.md` Section 5.3. Withdraw "It is the spatial multiplier." Report the
   A1 statistics, 50 of 207 parcels and 0.4961 of multi-buyer credited units infeasible, 0.1243
   dropped by the best single density, falling to 0.1531 and 0.0354 with one temporal factor.
   Keep the distance gradient and the concordance as evidence of spatial content, which they
   remain, and state that they bound the spatial share rather than establish it.
3. `manuscript/MANUSCRIPT.md` Section 5.2 and Table 3. Withdraw "nothing near 0.87 or 0.91 ...
   comes close". Print the grid actually refitted, 53 pairs over 13 values on a 0.05 lattice,
   and the nine workbook ratios in [0.80, 1.00) that were not in it.
4. `manuscript/MANUSCRIPT.md` Section 3.2. Correct 994 to 813 against the 4,969 area-parcel
   denominator, or restate the sentence on the 6,482 all-module denominator Section 5.7 uses.
5. `manuscript/MANUSCRIPT.md` Sections 5.4, 6 and 7. Mark 0.906, the 0.834 to 0.906 range and
   the 14.2 per cent as reproducible but not robustness-tested. The assumption-free premium
   floor of 9.3 per cent is arithmetic and may stand.
6. `results/v2_results.json` and `attacks/V2-RUN.md`. Correct A6 from OVERTURNED to SURVIVES on
   the decomposition limb and UNTESTED on the post-stratification limb, and record the dead
   control at line 235 of `code/v2/08_a6.py`.
7. `RESULTS.md`, `manuscript/response-to-reviewers.md`, `manuscript/UK20.docx`, `figures/`.
   The withdrawal sweep found the register's twenty distinctive strings in 272 places across 17
   files. The relabel of H touches all of them.

## 10. Verdict and ladder

**Submission ready: no.** The manuscript cannot go to a journal unchanged. Its stated point of
difference from the nearest neighbour is identification, in its own words "what survives as a
contribution is not the descriptive distribution but the method that recovers it", and the
identifying assumption is falsified on half the credited units where it is testable.

The repair is real work but it is bounded and it is interesting. Fitting m times tau jointly,
with tau restricted to the workbook's G-4 column, is the paper the data actually support, and
A1 already shows that the joint model fits where the spatial-only model does not: infeasibility
0.1531 against 0.4961. That is a better result than the one currently claimed, and it is
honestly obtainable.

**Honest ladder: Land Use Policy after the relabel and a joint spatial-temporal refit, else
People and Nature or Journal of Environmental Management. Below Ecological Economics as
written**, because Ecological Economics is where the identification claim was meant to be the
contribution, and that claim has failed. Ecological Economics comes back into range only if the
joint recovery identifies and the spatial share can be separated and reported.

Two things not to lose in the repair. Section 5.9's composition-immunity claim is now certified
against live controls, which is more than it had before. And the audit allegation that the
in-district falsification is an algebraic identity is withdrawn: the test has real power on the
two thirds of its sample where the parcel level is identified.
