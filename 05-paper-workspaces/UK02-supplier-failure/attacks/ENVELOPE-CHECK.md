# UK-2 ENVELOPE CHECK — the margin hazard ratio over the paper's own candidate space

Date: 2026-08-07
Tool: `_shared-tools/candidate_space.py` v1.0 (levels read off the pipeline source by AST
extractors; a hand-written list is refused by construction)
Runner: `code/v2/a7_envelope_space.py` → `code/v2/a7.log`, `code/v2/a7_out.json`
Python: `_shared-credit-data/.venv/bin/python`. Nothing written to `results/`.

---

## 1. What was measured

**Statistic.** The margin hazard ratio per 500 GBP/yr of margin decrease — `exp(beta)` on the
margin term of the paper's own population Poisson/negative-binomial hazard model with the
census count as offset. This is the paper's real estimator, not a surrogate.

**Published bound under test.**

| Where | What the manuscript publishes |
|---|---|
| Abstract | "the hazard ratio is 2.73 per 500 GBP/yr of margin decrease" |
| Abstract | "Deleting the crisis window is a family of 33 admissible choices, not one; the estimate stays above 1.6 in all 33, and 7 return $p \geq 0.05$" |
| §6.2 / Table 3 | 2.73 (1.95 to 3.82) SOQ; 3.03 (1.94 to 4.74) EOQ |
| §6.2 | clipped form 3.31 to 3.76; negative binomial 2.79 to 3.18 |
| §6.2 | ex-crisis 1.66 (SOQ) and 1.68 (EOQ); family minimum 1.61; 21.2% of the 33 intervals cover 1.0 |

So the widest envelope the manuscript asserts for this quantity is **1.61 to 3.82**, with a
floor claim of **1.6 across the 33-member deletion family**.

---

## 2. The space, derived (not typed)

Three pipeline sources were parsed and audited:

| Source | sha256 (16) | lines |
|---|---|---|
| `code/06_redteam_analysis.py` | `4fdc4612f9667840` | 525 |
| `code/v2/a3_leaveout_windows.py` | `337355ec7b43be0e` | 169 |
| `code/v2/a1_price_level_race.py` | `80987871eca1aa7e` | 166 |

Five grid dimensions came out of them:

| Dimension | Levels | Extractor / provenance |
|---|---|---|
| `D_offset` | 2 — `active_suppliers_soq`, `active_suppliers` | `for_loop_levels(target="off")` over `for off, tag in OFFS`, 17 call sites in `06` |
| `D_margin_form` | 2 — `squeeze_500` (signed), `squeeze_clip_500` (clipped) | `assigned_subscript_keys(within="load")`, selected to the margin columns `load()` builds |
| `D_dummy` | 2 — cap-in-force dummy in / out | `for_loop_levels(target="wd")` over A1's `for wd in (True, False)` |
| `D_family` | 2 — Poisson, NB(α=1) | `off_level` on `fit(family=None)` + `keyword_literals("alpha")` |
| `D_deletion` | 415 — A3's 414 contiguous (start, length) windows plus its L=0 member | `data_derived` anchored on A3 line 32, flagged runtime-derived (L3) |

**Product 6,640 → 8 excluded as degenerate → 6,632 admissible → 6,393 evaluated.**
The 8 exclusions are `deletion=(0,12)` (which removes every pre-cap quarter, so `cap_in_force`
is identically 1 and the dummy duplicates the intercept) crossed with `dummy=True` — A3's own
`refit()` drops that column, making the two dummy levels one specification there.
239 cells were not computable on the data: 168 because the deletion annihilates the clipped
covariate, 71 because the fit did not converge.

The under-enumeration audit surfaced **25 further varying constructs**; each is claimed by a
dimension or dismissed with a written reason printed in the report (`a7.log`). The
substantive dismissals are recorded in §6 below.

**Fitter validation.** The numpy IRLS/HC0 fitter used here reproduces the paper's own
`statsmodels` GLM to a worst relative difference of `3.6e-06` across offsets × forms ×
families (the residual is statsmodels' looser deviance tolerance). It also reproduces every
published cell exactly:

```
abstract 2.73 (SOQ, signed, no deletion)   HR   2.730 ( 1.950-   3.822) p 4.92e-09 [40q 51ev]
EOQ 3.03                                   HR   3.033 ( 1.939-   4.744) p 1.16e-06 [40q 51ev]
clipped SOQ 3.31                           HR   3.305 ( 2.222-   4.916) p 3.6e-09  [40q 51ev]
clipped EOQ 3.76                           HR   3.756 ( 2.219-   6.358) p 8.32e-07 [40q 51ev]
ex-crisis SOQ 1.66                         HR   1.665 ( 1.232-   2.248) p 0.00089  [37q 25ev]
ex-crisis EOQ 1.68                         HR   1.679 ( 1.235-   2.283) p 0.000949 [37q 25ev]
```

And it reproduces all three of the paper's registered family statistics exactly: minimum
**1.6103** (manuscript: 1.61), **7 of 33** with $p \geq 0.05$ (manuscript: 7), **7 of 33**
intervals covering 1.0 = 21.2% (manuscript: 21.2%). The published arithmetic is correct.

---

## 3. The true extremes

```
MINIMUM  0.156348
    D_offset=active_suppliers_soq | D_margin_form=squeeze_clip_500 | D_dummy=True
    | D_family=poisson | D_deletion=(22,12)   drop 2021Q3..2024Q2 (12q)
    HR 0.1563 (2.21e-06 to 1.1e+04) p = 0.745   [28 quarters, 24 failures]

MAXIMUM  3469.23
    D_offset=active_suppliers | D_margin_form=squeeze_clip_500 | D_dummy=False
    | D_family=1.0 | D_deletion=(21,6)        drop 2021Q2..2022Q3 (6q)
    HR 3469 (70.6 to 1.7e+05) p = 4.08e-05     [34 quarters, 24 failures]

cells evaluated 6,393 of 6,632 admissible (6,640 in the full product)
```

**Both extremes lie outside the published 1.61–3.82 envelope, and the minimum lies on the
unfavourable side of the null.** But neither is an identified estimate: both sit at cells
where the deletion strips the clipped covariate down to one or two non-zero quarters, and
their intervals span four to ten orders of magnitude. Reporting 0.156 as "the paper's true
lower bound" would be as misleading as the star it replaces, so §4 gives the identified read.

### The one-at-a-time star, measured

```
base cell: SOQ | signed | dummy in | Poisson | no deletion
star touches 409 of 6,393 evaluated cells (6.40%)
star range   [1.02761, 5.47138]
TRUE range   [0.156348, 3469.23]
*** true minimum OUTSIDE the star, lower by 0.871
*** true maximum OUTSIDE the star, higher by 3463.8
```

Note what the star alone already shows: varying **one** dimension at a time from the headline
cell, the margin hazard ratio reaches **1.028**. That is below the abstract's 1.6 floor and it
does not require a single joint variation — only that the deletion range over A3's own full
414-window enumeration rather than the 33-member subfamily.

---

## 4. The identified read — the decision-relevant number

Restricting to cells whose 95% interval excludes 1.0 (the paper's own significance criterion):

| Sub-space | n significant | Least-favourable identified HR | Winning cell |
|---|---:|---|---|
| Full derived space | 6,039 | **1.5013** (1.02 to 2.22), p = 0.041 | SOQ, signed, **dummy out**, Poisson, drop 2020Q4–2022Q1 (6q), 34q/21ev |
| A3's 33-window subfamily | 398 | **1.5013** (1.02 to 2.22), p = 0.041 | same cell |
| Dummy **in**, as Methods 5.1 requires | 2,998 | **1.5140** (1.07 to 2.15), p = 0.020 | SOQ, **clipped**, dummy in, Poisson, drop 2020Q1–2022Q2 (10q), 30q/19ev |
| **Dummy in, inside A3's own 33** | 210 | **1.5281** (1.16 to 2.02), p = 0.0028 | SOQ, **clipped**, dummy in, Poisson, drop 2021Q3–2022Q2 (4q), **36q/25ev** |
| Dummy in **and** signed form | 1,498 | 1.6062 (1.22 to 2.11), p = 0.00066 | SOQ, signed, dummy in, Poisson, drop 2020Q1–2022Q1 (9q) |

The fourth row is the counterexample that matters. That cell:

- uses **SOQ**, the paper's primary exposure convention;
- uses **Poisson**, the primary family;
- carries the **cap-in-force dummy** that Methods 5.1 says the margin coefficient needs;
- uses the **clipped covariate form**, of which §6.2 says "The result does not depend on the
  signed form";
- deletes a **four-quarter window containing 2021 Q4** — a fully paid-up member of the very
  33-member family the abstract quotes;
- retains **36 quarters and 25 failures**, and returns a tight interval, 1.16 to 2.02,
  p = 0.0028.

It returns **1.53**, below the abstract's published floor of 1.6, at a well-identified cell
inside the paper's own family. The last row shows why the published floor holds where it does:
it is specific to the signed form, and it clears 1.6 by 0.006.

All four decisive cells were re-fitted independently with the paper's own `statsmodels`
fitter (`smf.glm(..., family=Poisson(), offset=log(N)).fit(cov_type="HC0")`) and agree to
four decimal places:

```
drop 2021Q3..2022Q2 L=4 in33=True  clipped + cap_in_force  HR 1.5281 (1.158-2.017) p=0.00276  36q 25ev
drop 2020Q4..2022Q1 L=6 in33=True  signed, no dummy        HR 1.5013 (1.017-2.217) p=0.0410   34q 21ev
drop 2020Q1..2022Q2 L=10 in33=False clipped + cap_in_force HR 1.5140 (1.067-2.149) p=0.0203   30q 19ev
drop 2020Q2..2022Q1 L=8 in33=True  signed + cap_in_force   HR 1.6103 (1.236-2.097) p=0.000408 32q 20ev
```

### Sub-space extremes and how often the floor fails

| Sub-space | cells | min | max | below 1.0 | below 1.6 |
|---|---:|---|---|---:|---:|
| Full derived space | 6,393 | 0.1563 | 3469.2 | 90 (1.4%) | 246 (3.8%) |
| **Paper's own scope** (signed + Poisson + dummy, 33 + none) | 68 | **1.6103** | 5.8229 | 0 | **0** |
| Signed + Poisson + dummy, all 414 deletions | 810 | 1.0276 | 5.8229 | 0 | 6 (0.7%) |
| Signed form, every family / dummy / deletion | 3,281 | 0.3427 | 7.4419 | 63 (1.9%) | 195 (5.9%) |
| **A3's 33, every form / family / dummy / offset** | 504 | 0.4301 | 3469.2 | 15 (3.0%) | **85 (16.9%)** |
| No deletion, every form and family | 16 | **2.7299** | 4.8343 | 0 | 0 |

Two readings fall straight out.

1. **The abstract's headline 2.73 is not an overstatement — it is the least-favourable of the
   16 no-deletion cells.** Every other covariate form, family and dummy setting at the full
   sample returns a *larger* gradient, up to 4.83. That part of the claim is conservative.
2. **The floor claim is a one-at-a-time statement presented as a family sweep.** Hold form,
   family and dummy at the headline and the floor over the 33 is 1.6103 — exactly as
   published. Let those three range as well, over the same 33 deletions, and 85 of 504 fits
   (16.9%) fall below 1.6, 15 fall below 1.0, and **106 of 504 return $p \geq 0.05$** against
   the 7 of 33 the abstract reports.

---

## 5. Verdict and the edit the manuscript needs

**Status: WEAKENED.** Not overturned. The headline point estimate is exact and conservative
within its own sample; the direction never reverses at any identified cell; the three
registered family statistics reproduce to the digit. What does not survive is the *scope* of
the robustness sentence: "stays above 1.6 in all 33" is true of 33 fits, not of the 504 the
paper's own covariate-form, family and dummy choices generate over those same 33 deletions.

This is the first bound in the programme whose *arithmetic* survived contact with its own
candidate space. It is still the case that the true extreme sits outside the published range
and on the unfavourable side.

### Required edit (abstract, replacing the present sentence)

> Deleting the crisis window is a family of 33 admissible choices, not one; with the covariate
> form, count family and cap dummy held at the headline the estimate stays above 1.6 in all 33
> and 7 return $p \geq 0.05$, but letting those range jointly with the deletion, over the
> 6,632-cell product space the pipeline itself defines, the least-favourable well-identified
> estimate is 1.53 (1.16 to 2.02) and 106 of the 504 crisis-deletion fits return
> $p \geq 0.05$.

Section 6.2 needs the matching correction: the sentence "The result does not depend on the
signed form" is verified only at the full sample, and should say so, since it is the clipped
form combined with a crisis deletion that produces the 1.53.

Table C2's caption should stop describing the 33 as "the family" and describe it as the
deletion axis of a larger product space, with the 1.53 cell named.

**This pass measures only. No manuscript file was edited.**

---

## 6. What the space does not range over, and why

Every dismissal is printed in `a7.log`. The three that could move the answer:

1. **Adjusted / joint specifications** (margin entered alongside gas, momentum, the surplus
   arm or the entrant-pool share). Dismissed because Methods 5.2 says of the price-level joint
   model that its coefficients "are not a gradient and are never quoted as one", and §5.3 says
   the same of margin-plus-momentum on stated collinearity grounds (μ-weighted correlation
   0.94 to 0.95). **This dismissal is not conservative.** Refitted at the base cell:

   | Added covariate | margin HR |
   |---|---|
   | `gas_50gbp` | 9.418 (2.871–30.898) |
   | `mom6_500` | **1.191** (0.732–1.938) |
   | `mom12_500` | **0.715** (0.383–1.335) |
   | `surplus_500` | 2.529 (1.565–4.086) |
   | `entrant_share_soq` | 5.693 (2.688–12.058) |

   A reader who rejects the manuscript's scoping takes the minimum *lower*, to 0.715 at the
   full sample with no deletion at all. That is a scoping argument the manuscript makes
   explicitly and in advance, so it is honoured here — and reported rather than buried.

2. **Lagged specifications** (`squeeze_500_l1`, `_l2`). A different estimand, published under
   its own labels L1b and L2b in Table C1 (1.86 and 1.43 full sample; 1.16 and 1.18 ex-crisis).
   Not levels of the contemporaneous gradient the abstract quotes.

3. **The covariance estimator** (HC0 vs HAC(4), and the moving-block bootstrap). These move
   the interval and never the coefficient, so they cannot enter a space over the point
   estimate. Stated gap: **this exercise bounds the point estimate, not the interval.**

Stated blind spots carried over from the tool (L1–L6): dimensions outside the three files
parsed are invisible; `D_deletion` is runtime-derived (L3); continuous parameters are
enumerated only at the values the code names, so 6,632 is a **lower bound** on the true space.

---

## 7. Postscript: the repair landed, 2026-08-07

§5's statement that no manuscript file was edited describes the measurement pass only. The
repair pass that followed on the same date applied the required edit and its consequences:
the abstract carries the recommended replacement sentence plus the winning cell, and Highlight
4, §1, §5.5 (a new paragraph defining the space), §6.2 (the form-independence claim scoped to
the full sample, and a new paragraph giving the extremes, the identified reads and the 504-fit
significance count with the cell beside each), §7.1, §8, §9, the Table C2 caption, the data and
code statement, `manuscript/response-to-reviewers.md` (a new addendum item 4) and
`manuscript/visual-abstract.py` were brought into line. `manuscript/UK02.docx` was rebuilt and
passes the G4 self-check. No number in this file was changed by that pass.

---

## Correction to the required edit above, 2026-08-07

The recommended abstract sentence in the block above attaches 1.53 to the whole 6,632-cell
space. That attribution is wrong and is not what the manuscript now says. 1.53 is the extreme
of one restricted cut only, the 210 identified fits that keep the cap-in-force dummy and stay
inside the 33-member deletion family. Read the four cuts off the table in section 4 above and
off `code/v2/a7.log`:

- whole space, 6,039 identified fits: 1.5013 (1.02 to 2.22), p 0.041, at SOQ, signed form,
  dummy out, Poisson, deletion of 2020 Q4 to 2022 Q1, 34 quarters and 21 failures;
- the same cell is the extreme of the 398 identified fits inside the 33-member deletion family;
- cap dummy in, 2,998 identified fits: 1.5140 (1.07 to 2.15), p 0.020, at SOQ, clipped form,
  Poisson, deletion of 2020 Q1 to 2022 Q2;
- cap dummy in and inside the 33, 210 identified fits: 1.5281 (1.16 to 2.02), p 0.0028, at SOQ,
  clipped form, Poisson, deletion of 2021 Q3 to 2022 Q2;
- cap dummy in and signed form, 1,498 identified fits: 1.6062 (1.22 to 2.11), p 0.00066, at SOQ,
  Poisson, deletion of 2020 Q1 to 2022 Q1.

The manuscript, both letters and the graphical abstract now quote 1.50 with its cell wherever
the 6,632 is named, and quote 1.53 only under its own restriction, which is named beside it.
The block above is kept as written so the record of what this pass recommended is intact; it is
not the wording to copy.
