# UK-8 attack register, adversarial protocol v2

Role: ADVERSARY. Written 2026-08-06 before any v2 analysis was run. Append-only from
this point; later amendments are appended with reasons and never overwrite.

Paper: `UK08-scenario-backtest`, recorded SUBMISSION READY, target Journal of
Financial Stability. Manuscript Rev 4 (2026-07-18), RESULTS.md Rev 4 (2026-07-16).

## Blind status, stated plainly

Read: `README.md`, `RESULTS.md`, `BLOCKERS.md`, `audit/AUDIT.md`,
`manuscript/MANUSCRIPT.md`, the three files in `manuscript/red-team/`,
`data/raw/MANIFEST.md`, and the primary source `data/raw/boe_cbes_2021_results_may2022.pdf`
(78 pages, and the embedded raster of Chart 4.4, xref 97, 712 x 567 px).

Not read: `code/02_clean.py`, `code/03_analysis.py`, `code/03b_redteam.py`,
`code/04_figures.py` bodies. One bounded exception, disclosed: a grep restricted to
`^import`, `^from`, `sys.path` and `_shared` lines across `code/*.py`, run to answer
TASK TWO. No logic was read. There is no `results/` directory in this workspace and no
`SPEC.md`; the results object is `RESULTS.md` plus `data/processed/*.csv`, and
`RESULTS.md` is explicitly within my permitted reading.

Disclosure that matters for threshold-setting: the manuscript publishes both the
predictor (Table 2, the seven digitised Chart 4.4 values, three arms) and the outcome
(Table 3, realised per cent excess by sector, two count definitions; Table 6, rates).
Several statistics registered below are therefore computable by hand from the
manuscript alone, and I computed indicative values before fixing thresholds. Every
such value is flagged INDICATIVE below. Thresholds were set at principled levels
(sign change; the conventional 0.50 moderate-correlation boundary; the paper's own
reported figure) and not at the indicative values. The ADJUDICATOR should treat the
flagged attacks as having been registered with partial sight and weigh them
accordingly.

---

## Part 0. Claim accuracy: manuscript against results object

Checked first, per the batch A finding that the abstract is where things go wrong.

**0.1 The abstract's scope qualifier has been dropped.** RESULTS.md section 12 and
manuscript section 7.1 both write the claim correctly: "Measured against pre-pandemic
**levels**, every estimate is negative". The abstract writes "It was not positively
informative: every point estimate is negative (Spearman rho = -0.32, n = 7) ... and the
sign is not robust, reversing to +0.14 under sector-specific pre-trend counterfactuals
and to +0.04 on insolvency rates per active company." As written the sentence
contradicts itself inside one clause pair: if the sign reverses to +0.14 then not every
point estimate is negative. Highlight 3 carries the same defect in one bullet. This is
the UK-16 signature exactly: a scoped claim published unscoped.

**0.2 The abstract asserts a causal mechanism the paper elsewhere disclaims.**
Abstract: excess insolvencies "fell on low-energy-intensity services, **because**
targeted fiscal support shielded the flagged energy-intensive sectors". Section 5.5
says "no causal effect of energy prices on insolvencies is identified, and none is
claimed"; section 7.2 concedes "The shield explains why heavy industry did not fail; it
does not by itself explain why food and agriculture did"; section 7.3 lists the shield
as one of four mechanisms that cannot be apportioned. The abstract promotes one of four
unapportioned mechanisms to a causal connective. Attack A5 tests it.

**0.3 The manuscript misdescribes what Chart 4.4 measures.** Section 3.1: "the
projected change in the cumulative 30-year impairment rate (percentage points,
**relative to a counterfactual with no additional climate-related headwinds**)". The
Chart 4.4 footnote (p. 43) says the opposite: the bars are the "Cumulative thirty year
impairment rate on bank lending to selected sectors over the CBES scenarios, minus year
0 impairment rate", and "Impairments include **both** those that might have been
expected in a hypothetical counterfactual scenario in which climate risks did not
worsen further, **and** those related to climate risks materialising in the CBES
scenario." The net-of-counterfactual wording belongs to Chart 4.1 (p. 39) and Chart 4.3
(p. 41), neither of which is sectoral. RESULTS.md has this right ("vs year 0"); the
manuscript does not. Consequence: the paper regresses a net-of-baseline outcome
(excess insolvency) on a gross-of-baseline predictor. Attack A6 tests whether it moves
the number; the documentary correction is required either way.

**0.4 The manuscript applies a transition statistic to a set that is one third
physical-risk sectors.** Section 3.1: "The publication notes that projections for
**these** transition-vulnerable sectors implied roughly a third of scenario provisions
against 14% of exposures", where "these" is the seven. The Bank's sentence (p. 42) is
about "The sectors most affected by transition risks"; the same page separately assigns
"manufacturing, crop and animal production, and forestry and fishing" to the
physical-risk group and gives them a different statistic (about a quarter of provisions
in the No Additional Action scenario). See Part 3 and attack A2.

**0.5 Numbers that do reconcile.** Aggregate 58,894 expected / 78,588 actual / +33.4
per cent; the seven-sector expected and actual columns of Table 3 sum to the Table 7
flagged row (5,712 and 6,910) and the residuals to the rest-of-economy row exactly;
+21.0 per cent, +34.8 per cent and the ratio 0.898 all recompute; rho = -0.3214 from
Tables 2 and 3 by hand, matching the reported -0.321; the digitisation minimum adjacent
Late Action gap of 2.01 pp is correct. The arithmetic layer of this paper is sound. The
defects are in what is being correlated, not in the correlating.

---

## Part 1. Audit of the prior attacks (TASK ONE)

This paper carried an independent QA audit, a three-referee red team, and a Rev 4
red-team battery (`03b_redteam.py`) documented across RESULTS.md sections 3.2 to 3.8, 4,
5 and 7. Judgement below is on capability to contradict, not on whether the finding was
congenial.

**Genuine, and capable of failing. They did fail, and were honoured.**

| Prior attack | Capable? | Note |
|---|---|---|
| Sector-specific pre-trend baselines (RESULTS 3.2) | YES | Returned +0.143, reversing the sign; the paper adopted the reversal and rewrote the claim as a bound. This is the strongest piece of self-attack in the batch. |
| Exact permutation null and joint permutation, n = 7 (3.3) | YES | Returned P = 0.249 and joint p = 0.157; both undercut the headline and were reported. |
| Window start x end grid, 9 cells (3.4) | YES on the sign | A cell could have returned positive; none did. |
| Leave-one-out, both directions (3.5) | YES | Reported the unfavourable deletions alongside the favourable. |
| Exposure weighting (3.7) | YES | Could have overturned; strengthened instead. |
| Scenario scope check (3.8) | YES, and it fired | Found the previous "never positive" claim false and deleted it. |
| Powered flagged-versus-rest with three hardenings (4) | YES, and it fired | p = 0.058 at best, above 0.38 under every hardening; reported as insignificant rather than promoted. |
| Rates per active company (5) | YES, and it fired | Returned +0.036. |
| Audit reconciliation to published Tables 1b/1c (AUDIT 3, 6) | YES | Found the count definition wrong and moved the headline from -0.536 to -0.321. |

That is a materially better record than the batch A papers. Nine of the prior attacks
could have contradicted their claims and five of them did. The programme should say so.

**Not capable of failing. Deleted from the register per protocol section 2.**

1. **The digitisation Monte Carlo (manuscript section 4.3) is an algebraic identity.**
   Stated: "The smallest adjacent gap in the Late Action ranking is 2.01 pp ... with
   errors bounded by +/-1.0 pp no rank can flip, and a Monte Carlo over 20,000 draws per
   error width returns rho = -0.321 in every draw up to +/-1.0 pp." Two errors bounded
   by 1.0 pp sum to at most 2.0 pp, which is less than 2.01 pp, so no flip is possible
   by construction and the simulation cannot return anything else. The +/-2.0 pp result
   is equally determined: the only pair within reach is forestry and crop, and swapping
   them takes sum d-squared from 74 to 78, giving exactly the reported -0.393. Twenty
   thousand draws per width buy nothing. The honest sentence is that digitisation error
   within the stated bound cannot change any rank, which is a proof, not evidence.
   Protocol signature: algebraic identity.

2. **The 36-mapping grid (3.6) is a hand-written candidate list.** Food in three
   options, extraction in three, other manufacturing in two, crop in two. The options
   are reasonable and the grid is a real robustness, but it is enumerated by hand from
   "the defensible boundary choices" rather than derived from the SIC hierarchy the
   pipeline actually indexes, and it holds the seven-sector partition itself fixed. Not
   deleted, but it does not carry the weight the manuscript's "0 of 36" gives it.
   Protocol signature: hand-written candidate list.

3. **No attack in the whole battery varies the predictor.** Every one of the nine
   genuine attacks varies the outcome side: baseline, window, count definition,
   procedure margin, denominator, mapping, weighting, deletion. The predictor was
   treated as settled once the digitisation was verified against the pixels. Nobody
   asked what Chart 4.4 is a chart of, which arm is calendar-appropriate for the tested
   window, or whether the seven bars are one scale. Both of the findings in Part 3
   below live in that unattacked dimension.

4. **The three-referee red team added nothing on the primary source.** No referee
   mentions the delay decade, 2031, the physical-risk class, the chart's printed
   partition, or the year-0 baseline. Referee 1 posed the right question ("is the
   backtest legitimate, or a category error?") and answered it on the watchlist premise
   alone. Consistent with batch A section 4: a red-team folder is not evidence of
   verification.

---

## Part 2. What this paper inherits (TASK TWO)

**It inherits no shared code and no shared panel.** The import surface of all five
scripts is stdlib plus `requests`, `numpy`, `pandas`, `pypdfium2`, `scipy`,
`statsmodels`, `matplotlib`. There is no `sys.path` manipulation and no reference to
`_shared-credit-data`, `_shared-infrastructure` or `_shared-tools`. The workspace
carries its own pinned `.venv` and `requirements.txt`. The batch A section 3 failure
mode, one shared `assign_regime` making every regime boundary a vintage displacement,
has no analogue here: there is nothing shared to be defective.

**Data-level coupling is one raw file and one document.**
`insolvency_record_level_may2026.zip` is also used by UK-18 (petitioning creditors);
each workspace parses it independently. The CBES results PDF is also read by UK-34,
which was retired. Nothing flows between the workspaces.

**The real inherited object is a reading of a document, and it has already failed
once.** UK-34's `DISCOVERY.md` records, adjudicator-confirmed: "CBES carries zero
calendar node years across all thirteen of its projection arms, and none of its
seventy-eight pages carries a chart with a year axis." I re-established this
independently for the sectoral arm: Chart 4.4 is a single bar per sector per scenario,
its footnote anchors it to "year 0" and "thirty year", and the only calendar statement
anywhere near the sectoral output is textual (p. 22, Late Action carbon prices "remain
at US$30 until 2030"). UK-34's own certified output includes "a replication check
reproducing a rank correlation imported from this programme's own UK-8 to within
0.0004", so the two papers share the statistic as well as the source. If UK-8's reading
of the arm is wrong, UK-34's certified replication inherits the same error, and the
programme has two objects resting on it.

**What a defect there does.** A defect in the outcome build would be local and is the
best-verified part of the paper (exact reconciliation to Tables 1b and 1c, independently
re-derived by the audit). A defect in the predictor reading is not local: it moves the
headline, the abstract, the highlights, the visual abstract, Figures 2 and 4, sections
6.2, 6.4, 6.7, 7.1 and 9, and UK-34's replication check. Attacks A1, A2 and A6 sit
there.

---

## Part 3. What the ranking is actually read off (the specific risk)

Established directly from `data/raw/boe_cbes_2021_results_may2022.pdf`.

**F1. Chart 4.4 is not one ranking. It prints three labelled risk-channel classes.**
The chart carries three headers above the plot, "Transition-vulnerable", "Transition and
physical risk-vulnerable" and "Physical risk-vulnerable", separated by dashed vertical
rules. Verified programmatically rather than by eye: in the embedded raster the seven
bar groups sit at x = 88, 175, 262, 349, 437, 524, 612, and the two dashed rules are at
x = 226 and x = 400 (both columns show the same alternating bright and dark pattern
through the plot band, absent at every neighbouring column). The partition is therefore

- Transition-vulnerable: manufacturing coke and petroleum (C19), gas steam electricity
  and AC supply (D35);
- Transition and physical risk-vulnerable: petrol and gas extraction, mining and
  quarrying (B05-09), manufacturing other (C13-33 excl 19);
- Physical risk-vulnerable: manufacturing food (C10-12), crop and animal production
  (A01), forestry and fishing (A02-03).

The body text agrees: p. 42 assigns "manufacturing, crop and animal production, and
forestry and fishing" to "the sectors which are most exposed to physical risks" and
gives them their own provision share, separate from the transition sectors' third of
provisions on 14 per cent of exposures. The manuscript reproduces all seven values
correctly and the classes nowhere. Neither the audit, nor any of the three referees,
nor RESULTS.md mentions that the classes exist.

**F2. The tested arm's stress is scheduled to begin seven years after the tested window
closes.** p. 22: "In the Late Action scenario, carbon prices remain at US$30 until 2030,
and then rise steeply to over US$1,000 in 2050." pp. 9 and 21: implementation "is
assumed to be delayed by a decade". pp. 12 and 39: "Around 40% of these losses were
realised during the first five years **of transition**", that is 2031 to 2036. p. 42:
corporate losses are "significantly more concentrated in time in the late action
scenario". The paper's own section 3.1 states the delay ("a disorderly transition
delayed to 2031 and then compressed") and its section 3.2 nonetheless asserts that "The
scenario's core mechanism ... materialised over 2021 to 2024". Inside the delay decade
the Late Action path carries no additional transition policy; on the transition channel
it is the No Additional Action path. The window 2021Q3 to 2024Q4 lies wholly inside that
decade.

**F3. The comparison is not available at the resolution claimed.** There is no calendar
node on the sectoral arm and no year axis anywhere in the document, so nothing in the
publication licenses projecting a thirty-year cumulative sectoral ranking onto a
3.5-year sub-interval, and the Bank's own statement that Late Action losses are
concentrated in time says the projection is explicitly not uniform over the horizon.
The manuscript treats this as a horizon-and-unit caveat (section 8, limitation four).
It is stronger than a caveat: the document states the loss timing, and the stated timing
excludes the tested window.

---

## Part 4. Registered attacks

Every attack carries a falsification condition as a number and two positive controls.
An attack that fails either control is inadmissible and its claim is untested, which is
not the same as true. Verdicts are mechanical.

### Derived candidate space (used by A1, A2, A6)

Not written by hand. Enumerated programmatically from the dimensions the pipeline
already varies, read off RESULTS.md sections 3.1 to 3.8, 5 and 7:

```
arm            (3)  Early Action, Late Action, No Additional Action
count_def      (2)  official, broad
baseline       (7)  flat2019, seasonal2019, avg2018_19, avg2017_19,
                    lin_trend_drop, lin_trend_maxexcess, poisson_trend
win_start      (3)  2021Q3, 2022Q2, 2022Q3
win_end        (3)  2023Q4, 2024Q4, 2025Q4
margin         (4)  all, cvl_only, compulsory_only, administration_only
mapping       (36)  food3 x extraction3 x othermfg2 x crop2
weighting      (2)  unweighted, exposure_weighted
denominator    (2)  counts, rates_per_active_company
```

The ANALYST must build this grid by reflecting over the pipeline's own parameter
objects, print the cell identifier beside every reported number, and report the full
distribution, not a chosen slice. Cells that are structurally undefined (for example
compulsory_only outside 2023Q1 to 2024Q4) are recorded as undefined, not dropped
silently.

---

### A1. Scenario-arm calendar misassignment

**Claim attacked.** Abstract: "we test whether the CBES Late Action sectoral ranking was
informative about near-term insolvency. It was not positively informative". Also
Highlight 2, section 6.2, section 7.1, section 9.

**Confound.** F2. The Late Action arm holds carbon prices flat to 2030 and concentrates
40 per cent of its extra losses in the first five years of a transition that starts in
2031. The window 2021Q3 to 2024Q4 sits inside the delay decade, where Late Action is,
on the transition channel, the No Additional Action path. The paper tests the arm whose
stress the document schedules after the window ends, while the calendar-matched arm
sits unused in its own appendix.

**Exact computation.** For each of the three arms, compute Spearman rho against realised
per cent excess over the full derived grid above, with exact permutation p at n = 7.
Report per arm: the headline-specification rho (official, flat2019, 2021Q3 to 2024Q4,
all margins, base mapping, unweighted, counts), the median rho, and the share of defined
cells with rho > 0. Separately record, from the PDF, the sentence that fixes the Late
Action transition start, so the arm assignment is documented rather than asserted.

**Falsification condition (number).** OVERTURNED if, on the calendar-matched arm (No
Additional Action), the headline-specification rho is greater than 0.000 **and** the
median rho across defined cells is greater than 0.000. WEAKENED if the headline rho on
that arm is greater than 0.000 but the median is not. SURVIVES if the headline rho on
that arm is at most 0.000.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Replace the
outcome vector with the No Additional Action projection ranks plus Gaussian noise of
standard deviation 0.5 rank units, seed 0, 2,000 draws; run the attack unchanged. It
must return OVERTURNED in at least 90 per cent of draws.

**Positive control, claim TRUE by construction (must return SURVIVES).** Replace the
outcome vector with the reversed No Additional Action ranks plus the same noise, seed 0,
2,000 draws. It must return SURVIVES in at least 90 per cent of draws.

**INDICATIVE (disclosed).** From the manuscript's Tables 2 and 3 the No Additional
Action headline rho is +0.214 on counts and +0.571 on rates; RESULTS.md section 3.8
independently reports +0.214, +0.179 and +0.357 across official variants. Expect this
attack to fire. The threshold is the sign, chosen before the arm-wise medians were
computed.

---

### A2. Risk-channel block pooling

**Claim attacked.** Abstract: "It was not positively informative: every point estimate
is negative (Spearman rho = -0.32, n = 7)". Also section 6.2's sector anatomy ("Two of
the three lowest-projected-stress sectors ... carry the largest realised excess"),
Figure 2, the visual abstract, section 7.1.

**Confound.** F1. Chart 4.4 prints three risk-channel classes with dashed separators.
Bar heights are comparable within a class; the Bank never asserts they are comparable
across classes, and treats the physical trio separately in the body text. A 2021 to
2024 energy-price shock is an analogue of the transition channel only. Pooling three
labelled, non-comparable classes into one seven-point ordinal scale can manufacture a
negative pooled correlation from uniformly positive within-class correlations. The
paper's own anatomy sentence names the three physical-risk sectors as the drivers of
the negative sign without noting that they are the three the Bank did not flag as
transition-exposed.

**Exact computation.** Enumerate the 2^3 - 1 = 7 unions of the printed classes
programmatically from the divider positions recovered from the chart raster (columns 226
and 400 against bar-group centres 88, 175, 262, 349, 437, 524, 612), not from a written
list. For each union with n >= 3, compute Spearman rho against realised excess for every
arm and every outcome measure in the derived grid. In addition run a block-stratified
exact permutation test on the pooled seven-sector rho that permutes sector labels only
within printed classes, and report its p.

**Falsification condition (number).** OVERTURNED if the transition-exposed union
(Transition-vulnerable plus Transition and physical, n = 4) returns rho >= +0.500 under
the headline specification, **or** if the block-stratified permutation p for the pooled
negative rho exceeds 0.500 while both individually defined class-level rho values are
greater than 0.000. WEAKENED if exactly one of the two conditions fires. SURVIVES if
neither fires.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Synthesise
an outcome vector with a strictly positive within-class ordering in each class and a
class-level offset that makes the pooled rho negative (physical class shifted above the
transition classes by two rank units). The attack must return OVERTURNED.

**Positive control, claim TRUE by construction (must return SURVIVES).** Synthesise an
outcome vector by reversing the projection ordering within every class and removing the
class offset, so the ranking genuinely fails inside each class as well as pooled. The
attack must return SURVIVES.

**INDICATIVE (disclosed).** From the manuscript's own Tables 2, 3 and 6: the physical
class (n = 3) returns rho = +1.000 on every arm and on all three outcome measures
(official, broad, rates); the transition-exposed union (n = 4) returns +0.800 official,
+1.000 on rates, 0.000 on broad. The pooled -0.321 appears to be entirely a
between-class artefact. Expect this attack to fire. At n = 4 the exact one-sided p for
rho = +0.800 is 4/24 = 0.167, and at n = 3 the exact one-sided p for +1.000 is 1/6 =
0.167, so neither is significant, but both are stronger on the paper's own evidential
standard than the headline's 0.482 and both point the other way. The +0.500 threshold
was set at the conventional moderate-correlation boundary.

---

### A3. The abstract's unscoped universal

**Claim attacked.** Abstract: "every point estimate is negative". Highlight 3: "All rank
estimates negative, none significant; sign flips to +0.14 under pre-trends."

**Confound.** The paper's own output set contains positive rank correlations, and the
same sentence that asserts universality then reports two of them.

**Exact computation.** Enumerate every Spearman rho written into
`data/processed/rank_correlations.csv` and `data/processed/redteam_*.csv`, with no
filtering, and count those strictly greater than 0.000. Report the count, the maximum,
and the cell identifier of each.

**Falsification condition (number).** OVERTURNED if the count of positive rho values in
the paper's own output set is >= 1. WEAKENED if the count is 0 but the abstract's scope
qualifier differs from RESULTS.md section 12's. SURVIVES if the count is 0 and the
qualifiers agree.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Feed the
counter a synthetic output set containing exactly one rho of +0.001 among otherwise
negative values.

**Positive control, claim TRUE by construction (must return SURVIVES).** Feed the
counter a synthetic output set in which every rho is strictly negative and the two
scope qualifiers are byte-identical.

**INDICATIVE (disclosed).** RESULTS.md alone reports +0.143 twice (3.2), +0.036 in the
broad mapping grid with 2 of 36 positive (3.6), +0.214, +0.179 and +0.357 (3.8), and
+0.036 on rates (5). At least eight positives. This is a documentary check whose answer
is already visible; it is registered because the sentence is in the abstract and the
protocol puts the abstract in scope.

---

### A4. Pre-shock placebo window on the seven-sector backtest

**Claim attacked.** That the negative correlation is a property of the 2021 to 2024
energy crisis rather than a standing feature of these seven sectors. This underwrites
the abstract, sections 6.2 and 7.1, Figure 2, and the whole "first realised stress"
framing.

**Confound.** The battery varies the window only within the crisis (three starts, three
ends, all after 2021Q2). The backtest has never been run on a window in which no energy
shock occurred. If the same negative rho appears before the shock, the statistic
measures a stable cross-sectional feature of insolvency in these sectors and the paper's
attribution to the scenario's failure is unidentified. The pre-trend result in section
3.2 is direct evidence that this risk is live: the seven sectors were on materially
different trajectories before 2019.

**Exact computation.** Derive the placebo cell space from the panel's own quarters
(2016Q1 to 2026Q1): enumerate all triples (baseline year b, window start s, window end
e) with b >= 2016, s = Q1 of year b+1, e <= 2019Q4, and window length >= 4 quarters.
This yields six pre-shock cells and is generated by iteration over the panel's quarter
index, not written out. In each cell compute the headline-form rho for all three arms
and both count definitions, using the same excess formula as equation (1).

**Falsification condition (number).** OVERTURNED if the median Late Action placebo rho
across defined pre-shock cells is <= -0.321, that is at least as negative as the
crisis-window headline. WEAKENED if the median is <= -0.150. SURVIVES if the median is
greater than -0.150.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Generate a
synthetic 2016 to 2019 panel in which each sector's quarterly counts are drawn so that
the realised ordering equals the reverse of the Late Action ordering in every pre-shock
quarter. The attack must return OVERTURNED.

**Positive control, claim TRUE by construction (must return SURVIVES).** Generate a
synthetic 2016 to 2019 panel in which sector counts are exchangeable (no ordering), and
inject the reversed ordering only from 2021Q3. The attack must return SURVIVES.

---

### A5. The abstract's causal connective

**Claim attacked.** Abstract: excess "fell on low-energy-intensity services, **because**
targeted fiscal support shielded the flagged energy-intensive sectors". Highlight 5:
"Targeted energy-bill support shielded exactly the sectors the scenarios flag."

**Confound.** EBRS ran 1 October 2022 to 31 March 2023 and EBDS 1 April 2023 to 31 March
2024. The window opens 2021Q3, five quarters before any support existed, and gas prices
had already passed twice their 2019 average by 2022Q2. If the flagged group already ran
below the rest of the economy during the unsupported quarters, no shield can be the
reason. Section 7.2 already concedes half of this and the abstract does not.

**Exact computation.** Derive the sub-window space by intersecting the two policy date
ranges with the panel's quarter index, giving pre-support 2021Q3 to 2022Q3, EBRS 2022Q4
to 2023Q1, EBDS 2023Q2 to 2024Q1, post-support 2024Q2 to 2024Q4. In each sub-window
compute the flagged-versus-rest ratio of proportional rises against the flat 2019
baseline, and the Poisson difference-in-differences flagged-times-post coefficient with
division clusters as in section 6.6.

**Falsification condition (number).** OVERTURNED if the pre-support ratio of
proportional rises is <= 1.000, that is the flagged group was already below the rest
before any support existed, **and** the ratio does not fall by at least 0.050 between
the pre-support and EBDS sub-windows. WEAKENED if only the first holds. SURVIVES if the
pre-support ratio is greater than 1.000 and falls below 1.000 once support begins.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Synthesise
counts in which the flagged-to-rest gap is identical in all four sub-windows.

**Positive control, claim TRUE by construction (must return SURVIVES).** Synthesise
counts in which the gap is exactly zero in the pre-support sub-window and opens to the
observed magnitude from 2022Q4 onwards.

---

### A6. Gross versus net of counterfactual in the predictor

**Claim attacked.** Section 3.1's description of Chart 4.4, and through it the estimand
behind the headline rho and Table 2.

**Confound.** F1 and item 0.3. The bars are gross of the non-climate counterfactual and
measured against year 0, so their cross-sector ordering carries each sector's baseline
credit riskiness as well as its climate increment, while the outcome is an excess
measured net of a 2019 baseline. The within-document net proxy is the arm difference,
Late Action minus No Additional Action, which removes the common baseline component
sector by sector.

**Exact computation.** Recompute the headline rho over the derived grid with the
predictor replaced by (a) Late Action minus No Additional Action and (b) Late Action
minus Early Action, and report the change in rho against the gross predictor in every
defined cell.

**Falsification condition (number).** OVERTURNED if the Late Action minus No Additional
Action predictor moves the headline rho by more than 0.200 in absolute value. WEAKENED
if it moves it by more than 0.100. SURVIVES if the movement is at most 0.100.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Substitute a
No Additional Action vector chosen so the increment ordering differs from the gross
ordering by at least three adjacent transpositions.

**Positive control, claim TRUE by construction (must return SURVIVES).** Substitute a No
Additional Action vector proportional to Late Action, so the increment ordering equals
the gross ordering exactly.

**INDICATIVE (disclosed).** From Table 2 the increment vector is (17.0, 11.4, 25.9, 18.8,
1.7, 0.7, 0.0), whose ordering is identical to the gross Late Action ordering, so rho is
unchanged at -0.3214. Expect SURVIVES on the statistic. The documentary correction to
section 3.1 is required regardless of the verdict, and a SURVIVES here is itself worth
reporting: it is the robustness the paper currently claims by assertion.

---

### A7. Pre-shock placebo on the energy-intensity gradient

**Claim attacked.** Abstract: excess "fell on low-energy-intensity services". Section
6.8, Figure 3, and the claim in sections 6.5 and 6.8 that this gradient is more robust
than the seven-sector backtest because it survives rate rebasing.

**Confound.** The gradient has never been computed in a window without an energy shock.
If it is equally negative before the shock, it is a standing feature of the UK sectoral
insolvency distribution and carries no information about the energy crisis, and the
paper's "more robust" framing inverts: surviving one robustness while failing a placebo
is worse, not better.

**Exact computation.** Same six derived pre-shock cells as A4, on the 18 analysed SIC
sections: Spearman rho between ONS 2019 energy intensity and per cent excess, and the
OLS slope on log10 intensity, both count definitions.

**Falsification condition (number).** OVERTURNED if the median pre-shock placebo rho is
<= -0.189, at least as negative as the reported crisis-window value. WEAKENED if <=
-0.100. SURVIVES if greater than -0.100.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Synthetic
2016 to 2019 panel in which per cent excess is generated as a strictly decreasing
function of 2019 intensity plus noise.

**Positive control, claim TRUE by construction (must return SURVIVES).** Synthetic 2016
to 2019 panel in which per cent excess is independent of intensity, with the negative
gradient injected only from 2021Q3.

---

## Part 5. What is not attacked, and why

- The outcome build. Exact reconciliation to published Tables 1b and 1c was
  independently re-derived by the audit across the full section-by-year grid with zero
  discrepancies. Attacking it would waste the ANALYST's cycles.
- The digitised values. Two independent digitisations agree to 0.2 pp after the Rev 2
  calibration fix, and the ranks are provably invariant within the stated bound. The
  proof is not evidence (Part 1, item 1), but the values are not in doubt.
- The n = 7 power arithmetic. Section 3.3 is correct and is a genuine design control.
  UK-34 independently enumerated the exact two-sided five per cent critical Spearman
  value at n = 7 as 0.786, consistent with the paper's minimum attainable p of 2/5040.
- The validation-protocol contribution as such. It is a normative proposal and not
  falsifiable by this data. Note only that its own component (i), "a machine-readable
  rendering of the scenario's published sectoral output, with a stated precision and a
  rank-invariance argument", is the component that Part 3 shows was executed without
  reading the classes printed on the chart it rendered.

## Part 6. Order of execution requested

A2, then A1, then A4, then A5, then A3, then A7, then A6. A2 and A1 both bear on the
abstract's first claim and on UK-34's certified replication of the same statistic; if
either fires the manuscript's headline, highlights, visual abstract, Figures 2 and 4,
and sections 6.2, 7.1 and 9 all move, and the ANALYST should stop and report before
running the rest.

---

*Append-only from 2026-08-06. Amendments below this line, with reasons and timestamps.*

### Amendment 1, 2026-08-07 (repair pass, recording the ANALYST's machinery finding)

A defect in the batch-B attack machinery itself, found by the envelope check
(attacks/ENVELOPE-CHECK.md section 4) and fixed before any envelope number was
accepted. `v2_common.build_grid` passed the rate denominator to
`Panel.expected_vec` pre-summed over quarters; that function consumes the
quarter x sector exposure matrix, so with the pre-summed vector every sector's
expected count collapsed to the all-sector aggregate and the grid's 2,160
rates cells per arm were garbage (LA rates headline read +0.1429 against the
paper's published +0.0357). The paper's own pipeline (`03b_redteam.py`
section 6, Table 6) is and was correct; the defect lived only in the v2 grid.
Fixed at the call site in `v2_common.py` on 2026-08-07; acceptance test in
`envelope_check.py` reproduces Table 6 to the decimal (food +59.5, crop +48.1,
extraction +33.3, forestry +9.3, other +15.3, coke +11.1, utilities +2.0) and
the LA rates rho equals the published +0.0357.

Ripples on the V2-RUN.md A1 grid aggregates, reported in both directions:
LA and EA median rho -0.1495 to -0.2000, share positive 0.387 to 0.333;
NAA median +0.2078 to +0.1786, share positive 0.750 to 0.727. No adjudicated
verdict changes: A1's registered conditions still fire on the corrected grid,
and under every ordering admissible at the stated digitisation precision
(ENVELOPE-CHECK.md section 1); A2's within-class rates values were the
adjudicator's own independent rebuild; A4, A3, A7 and A6 never touched the
grid's rates cells.
