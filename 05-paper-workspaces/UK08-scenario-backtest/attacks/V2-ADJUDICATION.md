# UK-8 adjudication, adversarial protocol v2

Role: ADJUDICATOR. Wrote neither the register nor the analysis. Recorded 2026-08-06 against
`attacks/ATTACK-REGISTER-V2.md` (append-only, unamended) and `attacks/V2-RUN.md`.
Target journal Journal of Financial Stability. Manuscript Rev 4 (2026-07-18).

Adjudication is mechanical: a computed number against a registered threshold. Every
load-bearing figure below was rebuilt by the adjudicator from the raw sources on the shared
venv, SEED 0, not accepted from the results object.

---

## 1. Admissibility of the seven registered attacks

Both controls are checked for every attack. Where either failed, the attack is inadmissible,
its verdict does not count, and its claim is UNTESTED, which is not the same as true.

| Attack | claim FALSE returns | claim TRUE returns | Admissible | Verdict |
|---|---|---|---|---|
| A2 risk-channel pooling | OVERTURNED (union +1.000, block p 1.000) | SURVIVES (union -1.000, block p 0.042) | YES | **OVERTURNED** |
| A1 arm calendar misassignment | OVERTURNED 2,000/2,000 | SURVIVES 2,000/2,000 | YES | **OVERTURNED** |
| A4 pre-shock placebo, backtest | OVERTURNED (median -1.000) | SURVIVES (median -0.054) | YES | **OVERTURNED** |
| A5 abstract's causal "because" | OVERTURNED (all four ratios 0.899) | **FAILS** | **NO** | **UNTESTED** |
| A3 unscoped universal | OVERTURNED (count 1) | SURVIVES (count 0) | YES | **OVERTURNED** |
| A7 pre-shock placebo, gradient | OVERTURNED (median -0.388) | SURVIVES (median -0.041) | YES | **SURVIVES** |
| A6 gross versus net predictor | OVERTURNED (max delta 0.750) | SURVIVES (delta 0.000) | YES | **SURVIVES** |

**A5 ruling, upholding the ANALYST.** The registered claim-TRUE control is "counts in which
the gap is exactly zero in the pre-support sub-window". A zero gap is a ratio of proportional
rises of exactly 1.000. The registered map requires ratio strictly greater than 1.000 for
SURVIVES, so the registered construction evaluates to WEAKENED. The SURVIVES the code printed
came from the reconstruction landing at 1.0000000000000002, one unit in the last place above
the boundary. A control whose verdict is decided by floating-point noise rather than by its
construction does not demonstrate that the attack can fail. A5 is INADMISSIBLE and the
abstract's causal connective is UNTESTED. It is separately unsupported on documentary grounds
(section 3, item W7), which is not the same finding and does not depend on A5.

Six admissible attacks: four OVERTURNED, two SURVIVES. One inadmissible.

The ANALYST's seven recorded deviations were reviewed. None is load-bearing. Deviation 3
(A1 controls evaluated on a single rho rather than the grid median) is accepted because both
controls returned 2,000 of 2,000, and the adjudicator reproduced the A1 condition on his own
independently derived cell set.

---

## 2. Independent recomputation

Rebuilt from `data/raw/record_level/record-level-data.csv` and
`data/raw/boe_cbes_2021_results_may2022.pdf` without using any pipeline code. The PDF was read
with PyMuPDF, a different library from the pipeline's `pypdfium2`.

**The outcome build is exact.** 214,420 records, 203,686 England and Wales, 10,734 Scotland.
Official definition reproduces the published statistics to the last digit: 2023 total 25,164;
quarterly 5,957 / 6,403 / 6,007 / 6,797; Manufacturing 2023 1,993. Window totals 78,588
analysed, 79,650 all-section, 937 in section V, 125 in O, T and U. All as published.

**Every table reproduces.** Table 3 (all seven sectors, both definitions), Table 5 (four level
and three trend baselines), Table 6, Table 7, Table A1, Table A2 (18 sections, maximum absolute
difference 0.0000), Table A6, Table A7 (nine window cells), Table A8 (seven deletions), Table A9
(mappings and exposure weighting). The trend mechanism reproduces: extraction linear expectation
-21.9 and Poisson 36.2 against 124 realised; utilities Poisson 468.4 against 270. Headline
rho -0.32143, exact one-sided null P(rho <= -0.321) = 0.24881, gradient -0.1889 on counts,
-0.2549 broad, OLS slope -6.402 pp per tenfold intensity. The arithmetic layer of this paper is
sound, and the programme should say so plainly.

**A2 reproduces.** The three printed classes were confirmed by rendering the embedded raster
(xref 97, 712 by 567) and reading the chart directly: bold headers "Transition-vulnerable",
"Transition and physical risk-vulnerable" and "Physical risk-vulnerable" over two, two and three
bar groups, separated by dashed white rules. Within-class rho is **+1.000 in all three classes on
all three outcome measures** (official counts, broad counts, rates per active company). The
transition-exposed union at n = 4 returns **+0.800** official and **+1.000** on rates. The
block-stratified exact permutation over all 24 within-class relabellings returns **p = 1.000**:
the observed configuration is the one that maximises pooled rho. The only negative unions are the
two that mix physical with transition sectors (-0.500 and -0.100). Both registered conditions
fire, so the verdict is OVERTURNED however the register's internal "or" versus "exactly one"
wording is resolved.

**A1 reproduces.** No Additional Action, the calendar-matched arm, returns headline rho **+0.2143**
and, on the adjudicator's own 72-cell level-baseline enumeration, median **+0.0714** with 70.8 per
cent of cells positive; Late Action returns median -0.5357 with 0 per cent positive. Both registered
clauses hold. The documentary basis was re-extracted independently: carbon prices "remain at US$30
until 2030", implementation "delayed by a decade", "around 40% is realised during the first five
years of transition", losses "significantly more concentrated in time in the late action scenario".
The tested window 2021Q3 to 2024Q4 lies wholly inside the delay decade.

**A4 reproduces exactly.** Six derived pre-shock cells, twelve Late Action values: median **-0.3676**,
official only **-0.4107**, range -0.5357 to +0.2594. Registered threshold is at or below -0.321.
The negative correlation is present, and slightly stronger, in windows containing no energy shock.

**A7 reproduces exactly.** Median placebo rho **+0.1311**, official only **+0.1517**, range -0.3395 to
+0.4791, against a SURVIVES threshold of greater than -0.100. Nothing resembling the crisis-window
-0.189 appears before the shock.

**A3 reproduces exactly.** Twelve output files, **eight** strictly positive rho, maximum **+0.357**.

**A6 reproduces.** Late Action minus No Additional Action gives the increment vector
(17.0, 11.4, 25.9, 18.8, 1.7, 0.7, 0.0), rank ordering identical to the gross arm, delta 0.0000.
One caution the run did not record: its supplementary Late Action minus Early Action statistic is
**+0.7143 on the pipeline's unrounded values but +0.5357 on the published Table 2 values**, because
rounding ties other manufacturing with food at 0.2 pp. That statistic carries no verdict, and unlike
the headline it is not invariant to the stated digitisation precision. It should not be quoted as
though it were.

**The section 7.1 envelope was re-enumerated.** Restricted exactly as the sentence scopes it, four
level baselines by nine windows by 36 mappings by both count definitions at margin "all", unweighted:
**2,592 cells, range -0.8571 to +0.2500, 30 positive.** This matches the ANALYST's independent count
of the same slice. The adjudicator adds one fact the run did not separate: **all 30 positives are
under the broad count definition and none under the official definition**, so the paper has a true
and stronger statement available than the one it published.

---

## 3. Claim ledger

**CERTIFIED (7).**
C1. Aggregate excess 19,694 on 58,894.5 expected against 78,588 actual, +33.4 per cent, and the
exact reconciliation to Insolvency Service Tables 1b and 1c.
C2. Every table in the manuscript reproduces from raw sources to the last digit.
C3. The energy-intensity gradient, -0.189 on counts, -0.222 on rates, -0.255 broad, OLS -6.4 pp
per tenfold intensity, and its survival of the pre-shock placebo (A7, placebo median +0.131).
C4. A6: replacing the gross predictor by the within-document net proxy moves nothing, delta 0.0000
over 12,420 cells. The robustness the paper asserted is real.
C5. The n = 7 quantification: exact null P(rho <= -0.321) = 0.2488, joint p 0.157, power 0.963 at
true rho_s = 0.7.
C6. The sign is not identified across baseline families: level -0.179 to -0.714, trend -0.371 to
+0.143, with a traceable mechanism.
C7. Rates per active company return +0.036, driven by sector population growth.

**UNTESTED (4).**
U1. The abstract's causal "because targeted fiscal support shielded the flagged energy-intensive
sectors", and Highlight 5. A5 inadmissible.
U2. The validation protocol as a normative contribution. Not falsifiable by this data.
U3. Whether digitisation error matters. The Monte Carlo was deleted from the register as an
algebraic identity, so the confound has no admissible test; the values themselves are not in doubt.
U4. Whether the seven-sector partition is correct. The 36-mapping grid holds the partition fixed
and is a hand-written candidate list.

**WITHDRAWN (9).**
W1. "It was not positively informative" as a claim about the CBES Late Action ranking. A2, A4, A1.
W2. "every point estimate is negative (Spearman rho = -0.32, n = 7)". A3: eight positives in the
paper's own files, maximum +0.357.
W3. The pooled seven-sector rho as evidence that the ranking failed. A2: within all three printed
classes the ordering is exactly right, and the pooled negative is a between-class artefact.
W4. The section 7.1 and RESULTS section 12 envelope "-0.04 to -0.71 across four level baselines,
nine windows, 36 sector mappings, seven leave-one-out deletions and four procedure margins".
A one-dimension-at-a-time envelope published as a product-space bound; the product space runs
-0.857 to +0.250 with 30 positive cells.
W5. Section 6.2's "no Late Action variant within level baselines is positive". Contradicted by the
paper's own Table A9.
W6. Section 3.1's description of Chart 4.4 as "relative to a counterfactual with no additional
climate-related headwinds". The chart's footnote says the bars are gross of that counterfactual and
measured "minus year 0 impairment rate"; the wording quoted belongs to Chart 4.3.
W7. Section 3.1's "projections for these transition-vulnerable sectors implied roughly a third of
scenario provisions against 14% of exposures". The chart labels only two of the seven
"Transition-vulnerable", and the Bank gives the physical trio a separate statistic, about a quarter
of provisions in the No Additional Action scenario.
W8. Methods 5.3's "All p-values for rho are exact permutation values over the 7! = 5040 orderings"
and Table 4's caption. False in all 21 rows at n = 6 and n = 7; the pipeline writes scipy's
asymptotic value.
W9. Section 3.2's assertion that the Late Action mechanism "materialised over 2021 to 2024", and
Section 6.6's gloss that "the flagged group's rise was 10.2% lower" when +21.0 per cent is 39.7 per
cent below +34.8 per cent and 0.898 is a ratio of growth factors.

Counts: 7 certified, 4 untested, 9 withdrawn, of 20 adjudicated claims.

---

## 4. The headline

**It does not survive.** Four independent findings bear on it, all reproduced by the adjudicator.
The chart prints three risk-channel classes and the ranking is exactly right inside every one of
them. The pooled negative is at least as negative in pre-shock windows with no energy shock. The
arm tested is the one whose stress the document schedules to begin in 2031. And the universal
quantifier is contradicted by the paper's own output files.

The sentence the abstract should carry instead:

> Pooled across the seven published sectors the Late Action ranking correlates negatively with
> realised excess insolvency (Spearman rho = -0.321, n = 7, exact p = 0.498), but that pooled
> figure is an artefact of combining the three risk-channel classes the chart prints separately:
> within each class the projected ordering matches the realised ordering exactly (rho = +1.000 in
> all three, on official counts, on the broad definition and on rates per active company), and the
> same pooled negative appears in pre-shock windows containing no energy shock (median -0.368), so
> it is not a property of the energy crisis.

That is a better paper than the one written. The finding is no longer that a supervisory ranking
failed; it is that the widely available "it failed" reading is manufactured by a pooling the
publication never licensed, and that a validation protocol which renders a chart without reading
the classes printed on it will produce exactly this error. The protocol's own component (i) is what
failed here, which makes the finding self-demonstrating rather than merely embarrassing.

---

## 5. What the prior gates did and did not do

The register's audit of the v1 battery is upheld. Nine prior attacks could have contradicted their
claims and five did, including the pre-trend reversal the paper adopted against itself and the
audit that moved the headline from -0.536 to -0.321. That is a materially better record than any
batch A paper and it should be recorded as such.

Two gates did not fire. Every one of the nine varied the outcome side; not one varied the
predictor, and both A2 and A1 live in that unattacked dimension. And the three-referee red team
mentions the delay decade, the year-0 baseline and the printed classes nowhere. Batch A section 4
holds again: a red-team folder is not evidence of verification.

Shared-code exposure: none. Verified independently. The import surface is stdlib plus `requests`,
`numpy`, `pandas`, `pypdfium2`, `scipy`, `statsmodels`, `matplotlib`, with no reference to any
shared build. The batch A section 3 failure mode has no analogue here. The one inherited object is
a reading of a document, and UK-34's certified replication of this paper's rank correlation
inherits the A2 defect with it.

The results object at `results/v2_results.json` had been overwritten by a UK-7 process before this
run and was another paper's file. It now verifies as UK-8. The `paper` field of every batch B
results object should be checked before adjudicating.

---

## 6. Required changes

Named by file and claim. The withdrawal surface is at minimum five files, since
`manuscript/UK08.docx` carries all four defective sentences verbatim.

1. `manuscript/MANUSCRIPT.md`, `manuscript/UK08.docx`, `RESULTS.md`,
   `manuscript/cover-letter.md`, `manuscript/response-to-reviewers.md`: withdraw "not positively
   informative" and "every point estimate is negative"; replace with the section 4 sentence.
2. `manuscript/MANUSCRIPT.md` section 3.1 and Table 2, plus `manuscript/UK08.docx`: print the three
   risk-channel classes, correct "these transition-vulnerable sectors" (only two of the seven are so
   labelled), and correct the Chart 4.4 description to gross of counterfactual, minus year 0.
3. `manuscript/MANUSCRIPT.md` section 7.1 and `RESULTS.md` section 12: delete the "-0.04 to -0.71"
   envelope. The defensible replacement is that no cell in the 1,296-cell official-definition
   product space of four level baselines by nine windows by 36 mappings is positive, and that 30 of
   1,296 broad-definition cells are.
4. `manuscript/MANUSCRIPT.md` section 6.2: delete "no Late Action variant within level baselines is
   positive", contradicted by the paper's own Table A9.
5. `manuscript/MANUSCRIPT.md` Methods 5.3, Table 4, Table A3 and Figure 2 caption: either compute
   the exact permutation p-values or stop calling the asymptotic ones exact. Seven distinct values
   change, headline 0.482 to 0.498.
6. `manuscript/MANUSCRIPT.md` section 3.2 and 6.2: report that the tested arm's transition is
   scheduled from 2031 and that the calendar-matched No Additional Action arm returns +0.214.
7. `manuscript/MANUSCRIPT.md` section 8: add the A4 placebo as a limitation of the first order, or
   better, promote it into results. It is the strongest single result in this reverification.
8. `manuscript/MANUSCRIPT.md` abstract and Highlight 5: remove "because". A5 could not test it and
   sections 5.5, 7.2 and 7.3 already disclaim it.
9. `manuscript/MANUSCRIPT.md` section 4.3: restate the digitisation Monte Carlo as the proof it is.
10. `manuscript/visual-abstract.py`, `manuscript/visual_abstract.png`,
    `figures/Figure_2_backtest_scatter.png`: redraw with the three printed classes marked.
11. `manuscript/MANUSCRIPT.md` section 6.6: fix the "10.2% lower" gloss.

## 7. Ladder

Not submission ready. Journal of Financial Stability would receive a paper whose headline a referee
can falsify by looking at the chart it digitised.

After the rewrite that leads with the within-class result and the placebo: **Journal of Banking
Regulation**, with International Review of Financial Analysis as an alternative and Journal of
Financial Regulation and Compliance as the floor. **This is below Journal of Financial Stability**,
and the drop follows an adjudicated failure on the stated contribution. Energy Economics, the
paper's own fallback, fits only if the intensity gradient becomes the paper, which the A7 survival
would support but the current 18-section evidence is thin for.

One reservation on the downgrade, recorded honestly. This paper's data work is the best the
adjudicator has seen in this programme: an exact reconciliation to official statistics, every table
reproducing from raw sources, and a self-attack battery that fired five times and was honoured. If
the reframed version establishes the within-class result cleanly, a return to Journal of Financial
Stability is arguable at that point. It is not arguable now.
