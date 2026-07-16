# Referee report — Energy Economics

**Manuscript:** "Does the Label Lie? Modelled Energy Ratings, Metered Reality, and the Measurement Base of Green Credit"
**Referee 2** (applied econometrics; reproduction-focused)
**Recommendation: Major revision**

---

## 0. What I did

I did not take the manuscript's numbers on trust. I re-ran the reported quantities independently
against `data/processed/la_panel.csv` and `lsoa_panel.parquet` using the project venv, and separately
re-derived the EPC construction from the raw ODS (`data/raw/EPC_D3_domestic_floorarea_energyuse.ods`),
the ECUK workbook and the MoJ CSV. I read `code/01_download.py`–`04_figures.py`, `RESULTS.md` (Rev 2),
`analysis_output.txt`, `cleaning_log.txt`, `fig3_coefficients.csv`, `audit/AUDIT.md` and the three figures.

**The great majority of the paper reproduces exactly, and I want to say so plainly before the criticism.**
The following all matched to the reported precision, recomputed from the panels rather than read off
`analysis_output.txt`: national ratios 0.763 / 0.643 / 0.655 / **0.652**; 2024 LA median 0.674 (p10 0.497,
p90 0.783); 100% of 318 LAs below parity in 2022–24 and 98.4% in 2019; extremes 0.200 (Isles of Scilly) /
0.955 (Brent); cross-LA **r = 0.0191** per dwelling (Spearman 0.1016) and 0.0248 on intensity; 2019
r = 0.0129 / 0.0338; window-matched 2019 ratio **0.6488** (median 0.6745, 100% below parity); decile
gradient 2024 **0.602 → 0.830** (D1/D10 0.7257) and 2019 0.691 → 0.969 (0.7133); metered levels
D1 11,540 / D10 17,081; on-gas gradient **0.6028 → 0.8312**; off-gas medians 0.6931 (n=284) / 0.6995
(n=199); Census denominator 26,517,262 vs 24,783,164 (**+7.00%**) → **0.6981**; ECUK shares 17.775 /
20.115 / 20.301 / 20.429%; IMD WLS **+0.0260** (HC1 0.0083, p=1.65e-03); inversion betas +0.2924 /
−0.1813 / −0.1696 / +0.3310; **every** coefficient and SE in Tables 3 and 4, including the tenure-controlled
mortgage results (**+0.0999, p=4.28e-06** vs label **−0.0493, p=3.54e-03**; per-mortgaged **+0.1502,
p=5.11e-02**; **+0.4534, p=4.31e-06** with the share control); all of Table A5; LSOA supplement −0.1225
(SE 0.0242); mean intensities 230.1 vs 149.3; panel shape (142,688 / 1,272 rows, 318 LAs, 100% EPC coverage).

The D3 column semantics check out against the source's own published column to full float precision
(Adur 2008/4 = 341.0766; Manchester 2024/4 = 200.5135; Brent 2023/2 = 213.9285), the source header
mislabel is real and correctly handled, and my end-to-end re-derivation of `I(a) × A(a)` from the raw ODS
matches `la_panel.csv` to **3.6e-12** (Brent 14,723; Isles of Scilly 31,075; Manchester 15,320). Total
lodgements in the file = **29,304,942**, consistent with "roughly 29.3 million". This is unusually clean
data work and the audit's "reproduction exact" verdict is, on the pipeline outputs, correct.

That makes the failures below more consequential, not less: they sit almost entirely in numbers the
pipeline does **not** compute.

---

## MAJOR POINTS

### MAJOR 1 — The headline result (r = 0.019) is a pooling artefact, and it does not survive the paper's own off-gas restriction, which the paper runs for the level but never for the correlation

This is my central objection. The near-zero correlation is the paper's first headline claim (Abstract;
Highlights bullet 1; §1; §5.1; §5.5; §6.1; §8), and it is the premise on which §5.5 rests its licence to
treat label and meter as independent regressors. It is fragile in three separate ways, all of which I
computed from the paper's own panel:

| Subsample | n | Pearson r | Spearman |
|---|---|---|---|
| Pooled E&W (paper's headline) | 318 | **0.019** | 0.102 |
| England only | 296 | **0.157** | 0.171 |
| **Wales only** | 22 | **−0.826** | −0.652 |
| Household-weighted (as the rest of the paper weights) | 318 | **0.103** | — |
| Excl. Isles of Scilly + City of London | 316 | 0.038 | 0.104 |
| **Gas meters ≥ 70% of elec meters (paper's own Table A4 restriction)** | 284 | **0.388** | 0.340 |
| **Gas meters ≥ 85% (paper's own Table A4 restriction)** | 199 | **0.569** | 0.541 |

Three things follow.

**(a) Simpson's paradox in the headline number.** Twenty-two Welsh LAs carry r = −0.826 and drag a
pooled r of 0.157 down to 0.019. A statistic that is 0.157 in one country and −0.826 in the other is not
a description of "the label carries almost no cross-area signal"; it is an artefact of averaging two
populations with opposite-signed relationships. The paper never reports the correlation by country. It
must.

**(b) The paper applies its off-gas robustness selectively.** Appendix Table A4 restricts to on-gas LAs
and reports the *median gap ratio* (0.674 → 0.693 → 0.700), concluding in §5.2 that "Off-gas
mismeasurement does not drive the result either." But the identical restriction moves the *correlation*
from 0.019 to **0.388** and **0.569**. The paper runs the check, and reports it only for the quantity it
does not damage. On the paper's own preferred subsample (n=199 on-gas LAs, where the metered variable
actually measures total energy rather than an unknown fraction of it), r = 0.57 — a moderate-to-strong
association, not "close to noise" (§6.1), not "nearly orthogonal" (Abstract), not "essentially
uncorrelated" (§1).

**(c) The direction rules out range restriction as an excuse.** sd(modelled) falls 2,982 → 2,532 → 2,046
and sd(metered) 1,894 → 1,502 → 1,410 across those restrictions. Narrowing variance normally *attenuates*
r. That r *rises* to 0.57 anyway means off-gas areas are injecting exactly the measurement error one
would predict — unmetered oil/LPG missing from the numerator — and that this error, not the label's
uninformativeness, is doing much of the work in the headline.

§5.2's defence ("rescaling every area's ratio by a common factor changes neither the cross-area
correlation (r = 0.019)...") is true and beside the point: the on-gas restriction is a *subsample* change,
not a rescaling. Invariance to rescaling buys nothing here.

I am not saying the label is informative. r = 0.39–0.57 across areas is still a weak-to-moderate signal
for an instrument that gates capital requirements, and a paper honestly reporting "r = 0.16 in England,
0.57 among on-gas areas, ~0 pooled because of off-gas attenuation and a 22-LA Welsh reversal" would still
have a real and publishable measurement result. But it is a *different, smaller* result than the one in
the abstract, and the current framing does not survive the paper's own robustness check.

**FIXABLE-WITH-DATA / REPORTING.** Report r by country, household-weighted, and on the on-gas subsamples;
lead with the on-gas figure. The property-level register improves the modelled side and lets you condition
on main heating fuel directly. The metered-side off-gas attenuation is *not* fixable from open data, but
restricting the sample is available today. Recompute and restate the claim; do not defend the pooled 0.019.

---

### MAJOR 2 — The novel mortgage-distress claim is stated more strongly than the paper's own Table 4 supports, and the specification that rescues it is not a valid rescue

Credit first, because it is deserved: **the borderline result is reported honestly.** Table 4 row 2 carries
`+0.150 (0.077, p = 5.1e−02)` and §5.4 says in words "In the one uncontrolled per-mortgaged-household
specification the metered coefficient is borderline (+0.150, p = 0.051)". Both reproduce exactly
(+0.1502, p=5.11e-02). RESULTS.md §[3e] labels this "Honest reading (reported exactly as computed)". That
is what I want to see and I will not pretend otherwise.

The problem is the narrative built on top of it.

**(a) The claim inverts its own cleanest specification.** The per-mortgaged-household rate is the
denominator that actually matches the claim "areas whose households buy more energy record more mortgage
possession claims *per unit of mortgage exposure*". In that specification:

- metered: **+0.150, p = 0.051** — null at 5%
- label: **−0.268, p = 3.9e−04** — strongly significant, and larger in magnitude

So in the specification best aligned with the paper's thesis, the **label** is the significant regressor
and the meter is not. Yet §5.4 says "the meter dominates outright", §1 says "the metered measure dominates
outright", §5.5 says "the meter, not the label, carries the signal", and the Abstract, Highlights bullet 4
and §8 all assert the contrast without qualification. Table 4 is honest; the prose around it is not
calibrated to it.

**(b) The rescue control is not warranted on the grounds given.** §5.4 justifies the tenure-share control
as "strongly warranted since the share itself enters significantly". Statistical significance of a control
is not a criterion for its inclusion — that is a specification-search rationale, and in a paper whose
entire thesis is that a mismeasured regressor is being over-trusted, it is a bad look. The substantive
problem is worse: the control is the mortgaged share, and the *outcome already has the mortgaged count in
its denominator*. Regressing claims-per-mortgaged-household on the mortgaged share re-introduces the
denominator on the right-hand side. The diagnostics show it:

- metered triples, +0.150 → **+0.453**, on adding one control
- the control flips sign across specifications: **+0.070** (all-tenure rate) → **−0.610** (per-mortgaged rate)

A coefficient that triples on the addition of a control that is mechanically entangled with the outcome's
denominator is not "the full contrast restored" (§5.4). It is a different estimand, and +0.453 is not
comparable to +0.100. The paper should say so, or drop the specification.

**(c) Denominator issues the paper does not flag.** Census 2021 tenure is used as the exposure denominator
for **2025** claims — a four-year gap spanning the 2022–24 rate shock, which moved mortgage-holding
materially. Unflagged. Separately, `hh_mortgaged_all = hh_mortgaged + hh_shared_ownership`
(`02_clean.py` L278), but shared-ownership possession actions are commonly brought by the housing
association as *landlord* claims — so those households sit in the mortgage denominator while their
possession actions may land in the landlord numerator. Small, but it needs a footnote and a sensitivity
run excluding shared ownership.

**Mixed.** The specification and reporting problems are **FIXABLE-WITH-DATA** today: report the
per-mortgaged spec as the primary result with its p = 0.051, drop or reframe the share-controlled variant,
and use the register's property-level **tenure** field to build a real mortgage-exposure measure instead
of a Census-2021 share. But the underlying inference — "realized consumption is the financially binding
quantity" — is **FATAL-TO-THE-DESIGN** at this data layer: claims are LA-level, metering is LSOA-level,
and no open source links a meter to a mortgage. The register does not fix this, because property-level
*metering* is not public. The honest ceiling for this result is "an area-level association, borderline
under the matching denominator" — which is worth reporting, and is not what the abstract currently says.

---

### MAJOR 3 — §4.1 and Table A2 are not reproducible from the repository, and the numbers I recompute disagree with the manuscript

The Data-availability statement asserts: "every figure and every number in this manuscript is reproduced by
running the four scripts in order from public URLs." **This is false.** None of §4.1's Jensen quantities,
none of Table A2's rows (b)/(b′)/stacked, and none of the sd assumptions underpinning them are produced by
`01`–`04`. They exist only as prose in `AUDIT.md` and the manuscript, with no script. For a paper whose
central argument is that unverifiable modelled numbers should not be trusted, shipping unverifiable
modelled numbers in the bounding table is a self-inflicted wound.

I recomputed them from raw D3. Results:

| Quantity | Manuscript (§4.1, §7, Table A2) | My recomputation | Verdict |
|---|---|---|---|
| corr(cell mean I, cell mean A) | −0.045, over 6,557 cells | **−0.0449 over 6,557 cells** | **reproduces** (once the 18 `Unknown`-LA cells are dropped) |
| Between-cell bias, national | **+0.02%** | **−0.058%** (meter-wtd), −0.056% (lodgement-wtd), **−0.018%** (pooled) | **sign wrong** |
| Between-cell bias, LA range | **−0.45% to +0.65%** | **−0.829% to +1.027%** | **fails** (~1.6× wider) |
| sd(intensity) ≈ 80, sd(floor area) ≈ 45 | asserted, drives (b)/(b′) | not computed anywhere; cell-mean sds are **32.3** and **11.0** | **assumed, not measured** |

The sign error is the interesting one, because it runs *against* the paper. The grand-mean construction
sits **above** the cell-product construction (−0.018% pooled), which is the direction that supports the
paper's "I×A overstates, so the gap is conservative" argument. Reporting it as "+0.02%" gets the paper's
own point backwards. The LA range is also understated: §7 says "±0.65% at LA level" when the true spread
is −0.83% to +1.03% (min City of London E09000001; max W06000012).

I stress: **all of these remain economically negligible.** Sub-1% between-cell bias does not move a ratio
of 0.65. The substantive conclusion is untouched. But four numbers in a methods section are wrong or
unverifiable, and a referee who checks finds them in fifteen minutes.

**On the brief's question — is the within-cell argument sound, or hand-waving over an uncomputable term?**
The *directional logic is sound*. E[I·A] = E[I]E[A] + cov(I,A); with cov < 0, E[I]E[A] overstates the
stock-consistent modelled figure, the measured ratio is biased down, and the gap is conservative. Table A2
moves in the right direction. My complaint is not the algebra. It is that (i) the sign of the within-cell
covariance is asserted "in the literature" in §4.1 **with no citation at the point of use**, while doing
real work in the bounding; (ii) the magnitudes (sd 80 / 45) are invented; and (iii) the paper reasons from
*cell-mean* correlation (−0.045) to *within-cell* covariance, which is itself an ecological inference — in
a paper about ecological inference.

**FIXABLE-WITH-DATA — and now trivially so.** The bulk register (23.5M certificates with per-property
`total_floor_area`) makes cov(I, A) **directly computable**. The correct response is not to defend §4.1 or
tighten the bounds: it is to **compute E[I·A] per LA from the certificates and delete the entire bounding
exercise**, along with Table A2 rows (b), (b′) and the stack. Product-of-means was a workaround for an
aggregate-only source; the source is no longer aggregate-only. Recompute rather than defend.

---

### MAJOR 4 — The like-for-like ratio (0.519) misapplies the ECUK share: the correct figure on the paper's own source and logic is ≈ 0.50

The scope-wedge correction is right on the dimension I expected to be wrong, and I want to record that:
ECUK Table U3 carries **`Total - lighting` as a separate column**, and `03_analysis.py` L140 removes only
`Total - appliances` + `Total - cooking`, correctly **leaving lighting in** the metered figure to match
SAP scope (space heating + hot water + lighting). That is correct and I confirmed it against the workbook.

The error is on the fuel dimension. The share is computed as
(appliances + cooking) ÷ **`Total - domestic`**. But `Total - domestic` includes oil, solid fuel, heat
networks and bioenergy — **4,125 GWh in 2024** — and I verified those fuels carry **zero** cooking and
**zero** appliances: they are pure space/water heating. Meanwhile the paper's metered numerator is
**gas + electricity only**. So the paper divides an appliances+cooking numerator by a denominator
containing heating fuels its numerator never included. The share is therefore understated, and the
correction under-applied:

| Year | Paper's share | Correct share (÷ gas+elec) | Paper's LfL | Correct LfL |
|---|---|---|---|---|
| 2019 | 17.77% | **19.99%** | 0.627 | **0.610** |
| 2022 | 20.11% | **22.62%** | 0.514 | **0.498** |
| 2023 | 20.30% | **23.03%** | 0.522 | **0.504** |
| 2024 | **20.43%** | **23.25%** | **0.519** | **0.501** |

(2024 check: appliances + cooking = 6,944.7 GWh, of which 6,944.7 sits in gas+electricity; gas+elec total
= 29,868.75; 6,944.7 / 29,868.75 = 23.25%.)

**The direction favours the paper** — the true like-for-like gap is *deeper* (0.50, not 0.52), so no
conclusion is threatened and the "conservative" framing survives a fortiori. But "0.52" appears in the
Abstract, Highlights bullet 5, §1, §4.2, §5.2, Table 2, Table A1 and §8, and it is not what the correction
yields when applied consistently with the numerator it is applied to. Fix the arithmetic and the headline
band becomes ≈0.50–0.70.

**FIXABLE-WITH-DATA.** Pure arithmetic, available now, no register needed.

---

### MAJOR 5 — §6.1 cites Robinson and then commits the fallacy Robinson names

The paper's ecological discipline is, in general, genuinely good — §4.6, §7 first paragraph, the Robinson
cite [54], the caveats in the Figure 1/2 captions, "All estimates are area-level and associational" in the
Abstract. On the brief's question of whether the caveat is adequate: **for the three pattern claims, yes.**
The design supports "at the area level at which portfolios and mandates aggregate, the label carries little
signal" (subject to MAJOR 1), and that is a legitimate estimand honestly named.

§6.1 then breaks it:

> "If labels do not track realized energy costs across areas, then label-based risk differentials are more
> plausibly selection effects (who buys new, efficient homes) than cash-flow effects"

This is a claim about the **loan-level** data-generating process, inferred from an **area-level**
correlation. It is precisely the inference [54] exists to forbid — aggregation can destroy a correlation
that is strong at the unit level (and manufacture one that is absent). The paper cites Robinson to block
readers from inferring household-level accuracy *from* its area-level gap, then performs the identical
move in the direction it likes, against Guin et al. [5]. The hedge one sentence earlier ("This does not
contradict the loan-level finding") does not license the sentence that follows it; "relocates the burden of
proof" and "more plausibly selection effects" are doing exactly the contradicting.

The same slide is in §8 ("the model is close to orthogonal, across areas, to the cash flows that matter for
green credit") and, more mildly, in §1.

**FATAL-TO-THE-DESIGN.** No dataset the authors can obtain repairs this, because property-level *metering*
is not public and the register does not carry consumption outturns. There is no fix — the sentence must be
**withdrawn**, not supported. Reframe as: area-level aggregates of labels are weakly informative about
area-level realized consumption, which is a problem *for area-targeted policy and portfolio analytics*, and
is silent on the loan-level mechanism. That claim is defensible and still interesting.

---

### MAJOR 6 — Figure 2's 2019 line is built on 2020–24 certificates, and this is not disclosed

`03_analysis.py` L164 sets `lam = la[la.Year == 2024][...epc_modelled_kwh_per_dwelling_recent]` and uses
that **same 2020Q1–2024Q4 denominator for both the 2019 and the 2024 decile lines**. So Figure 2's "2019"
profile divides 2019 metered consumption by certificates lodged *up to five years later*. The
2019-vs-2024 difference in Figure 2 is therefore **purely** the change in metered consumption — the
denominator is literally identical.

The paper knows window-matching matters: §5.1 makes a point of the contemporaneous 2015Q1–2019Q4 check
(ratio 0.649), and `EPC_WINDOW_PRE` exists in the code. But Figure 2, its caption, §4.4 and §5.3 never
disclose that the 2019 line abandons it. §5.3's "The same gradient holds in 2019 (0.691 to 0.969)" invites
the reader to think 2019 uses 2019-era certificates. It does not.

The *shape* claim almost certainly survives (the denominator is constant within LA, so it cannot generate
a within-LA decile gradient), and §5.3's reading of the level shift as the crisis is correct — indeed it is
tautologically correct given the fixed denominator, which is itself worth saying. But this must be stated
in the caption and §4.4, and the pre-window version should be shown.

Two further problems with the same figure:

- **The title claims something the construction cannot support.** "deprived areas use far less energy than
  their EPC labels imply" — but LSOAs *have no labels* in this construction. The denominator is their LA's
  label. The caption concedes this ("Modelled consumption is only openly published at local-authority
  level"); the title asserts it anyway. Titles travel; captions do not.
- **The 1.0 "label = meter" reference line** invites reading the ratio as a household prediction error,
  which a ratio with an LSOA numerator and an LA denominator cannot be.

**FIXABLE-WITH-DATA — and the register fixes it properly.** The bulk register lets the authors aggregate
certificates to **LSOA** and build a genuine LSOA-level modelled denominator, eliminating the
mismatched-geography ratio entirely and turning §4.4's central caveat ("no open aggregate publishes
modelled consumption below LA level") into a solved problem. This is the single highest-value use of the
new data: the decile gradient is currently the paper's most quotable finding and its weakest construction.

---

## MINOR POINTS

1. **Abstract overstates the estimation base.** "MHCLG live tables, aggregating roughly 29.3 million lodged
   certificates" — I verified 29,304,942 for the *whole file* (2008Q4–2026Q1), but the estimates use the
   2020Q1–2024Q4 window: **8,162,916 lodgements**. §3.1's phrasing is accurate; the Abstract's and §1's are
   not. Say "8.2 million certificates lodged 2020–2024, from live tables aggregating 29.3 million".
2. **§3.4 gas coverage is the wrong figure.** "96.3% of LSOA-years have gas data" is the pre-drop number
   including Scottish data zones (`cleaning_log.txt` L5). The analysis panel is **97.2%** (`on_gas.mean()`
   on the retained 142,688 rows). Use the panel figure.
3. **MoJ unallocated share.** "about 2% of 2025 mortgage claims" → exactly **426 / 23,946 = 1.78%**
   (`la_code == '1000'`). Give the number.
4. **Figure 3's panels have four different x-scales**, so the visual invites a cross-outcome comparison
   that the units forbid — and it misleads in a way that *understates* the paper's own case. Scaled by
   outcome mean, mortgage +0.135 / 0.87 = **15.5%** and landlord +0.450 / 3.15 = **14.3%** — nearly
   identical, which the figure obscures entirely. Plot coefficients as % of outcome mean, or standardise
   the outcomes.
5. **Figure 3 shows the wrong specification.** The novel claim rests on Table 4 (tenure-adjusted); Figure 3
   plots the un-adjusted Table 3. The headline figure should show the specification the claim depends on.
6. **Table A5(a) drops the LILEE caveat.** The fuel-poverty row (+0.984, p=3.5e−13) appears with no
   mechanical-circularity note in the caption, though §5.4 and Table 3 carry it. Repeat it.
7. **Table A2's final row is a range where the arithmetic gives a point.** "(a)+(b′)+like-for-like ≈
   0.67–0.71" — 0.853 × (1 − 0.204) = **0.679**. State it exactly (and it moves under MAJOR 4).
8. **Table 2's "Modelled" column varies only through weights.** 19,885 → 19,874 across 2019–2024 is the
   *same* window measure re-weighted by that year's meters, not changing certificates. A reader will assume
   otherwise. Add a note.
9. **§5.1 reports r but never the slope.** "the cloud has essentially no slope" — give the regression
   coefficient and CI, since the slope, not r, is what an underwriter would use.
10. **Decile-analysis n is never printed.** §5.3 and Figure 2 assert 33,755 neighbourhoods; the LSOA
    supplement reports 33,754. Print the actual estimation n.
11. **§4.1 cites no reference at the point of use** for "its sign is negative in the literature (smaller
    dwellings are more energy-intense per square metre)" — the claim that carries the bounding argument.
12. **n = 295 vs 296** across outcomes is Isles of Scilly lacking possession data. Harmless and consistent
    with the paper treating Scilly as an artefact, but state it once.

---

## Answers to the specific questions in my brief

- **Do the reported numbers match the computed outputs?** Overwhelmingly yes — every spot-check named in
  the brief reproduced exactly (0.652; 100% of 318; r = 0.019; 0.602→0.830; 0.603/0.831; 0.698; the full
  Table 3/4 coefficient set including +0.100/p=4.3e−06, −0.049/p=3.5e−03, +0.150/p=0.051, +0.453). The
  exceptions are the like-for-like 0.519 (MAJOR 4) and the §4.1/Table A2 Jensen quantities (MAJOR 3) —
  which are, notably, the numbers the pipeline does not compute.
- **Is the ecological caveat adequate?** For the three pattern claims, yes — unusually so. It fails at
  §6.1/§8 (MAJOR 5), where the paper makes the loan-level inference it elsewhere forbids.
- **Does the registration-gated register undermine or merely bound the contribution?** It bounded it. That
  bound has now lifted, which converts several defences into obligations (MAJOR 3, MAJOR 6).
- **Is the Jensen argument sound or hand-waving?** The direction is sound; the quantification is wrong in
  sign and range and rests on invented sds; and the term is now computable, so compute it (MAJOR 3).
- **Is the tenure control adequate?** No (MAJOR 2). Is p = 0.051 reported honestly? **Yes** — in the table
  and in the text. Is the possessions denominator right? Broadly, with two unflagged problems (Census-2021
  staleness against 2025 claims; shared ownership).
- **Is LILEE circularity flagged everywhere it matters?** Yes — Abstract, §1, §3.3, Table 3 caption, §5.4,
  §6.4, §7, and a CAVEAT emitted in `analysis_output.txt`. No conclusion leans on it; §6.4 uses it *as* a
  caution about circularity, which is legitimate. Only Table A5(a) omits it (MINOR 6). **This is handled
  well.**
- **Is the scope wedge applied correctly?** On end-use categories, yes (lighting correctly retained). On
  fuel basis, no (MAJOR 4) — conservative in direction.

---

## Summary

**MAJOR: 6. MINOR: 12.**

**FIXABLE-WITH-DATA (recompute, don't defend):** MAJOR 1 (report by country / household-weighted / on-gas —
though the claim will have to shrink), MAJOR 2 in its *specification and reporting* aspect, MAJOR 3
(compute E[I·A] from the register; delete the bounding), MAJOR 4 (arithmetic), MAJOR 6 (build an
LSOA-level modelled denominator from the register), and all 12 MINOR points.

**FATAL-TO-THE-DESIGN (withdraw, don't fix):** MAJOR 5 in full, and MAJOR 2's causal/mechanism reading.
Property-level metering is not public; no obtainable dataset licenses the loan-level inference. The paper
must live inside the area-level estimand it names in §4.6 — which is a real contribution, and is not what
the Abstract, §6.1 and §8 currently claim.

This is a good paper with a real finding, careful data work, an honest audit trail, and a genuinely novel
join. I am recommending **Major revision** rather than rejection because the underlying contribution
survives every objection above — an area-level measurement test of the EPC against the meter, at national
scale, on open data, is worth publishing in this journal. But the headline as written does not survive the
paper's own robustness check (MAJOR 1), the novel claim is stated against its own table (MAJOR 2), and the
methods section contains numbers no script produces and that I could not reproduce (MAJOR 3, MAJOR 4). The
revision should be re-refereed against a re-run pipeline in which every manuscript number, including the
bounding table, is emitted by the code.
