# Response to Reviewers — UK-7

Manuscript: "When the Wind Pays Back: Revenue Risk, Negative-Price Carve-Outs, and the Activation Option in Great Britain's CfD Portfolio, 2016-2026"
Previous title: "When the Wind Pays Back: Cannibalisation, Negative Prices, and Credit Risk in Great Britain's Renewables Fleet"
Round: G5 red team (three referees, all Major revision) · Date: 16 July 2026, revised 7 August 2026
Governing adjudication: `ADJUDICATIONS.md` §A3 (binding) · Source of all numbers: `RESULTS.md` Rev 4

---

## 0. Summary of the revision

Every point raised by the three referees has been addressed. The paper has been restructured, retitled, and extended with six new computations, and subsequently corrected after an internal adversarial verification round (see §0a). The headline changes:

1. Retitled to state what is measured: revenue risk, the negative-price carve-outs, and the activation option. "Credit Risk" and "Renewables Fleet" are gone.
2. The AR3 activation option is now the lead finding (Section 6.1), quantified from metered output at £80.96 m on the stated conventions, with its full range across all 1,080 admissible computation conventions (£0 m to £242.28 m, Table A8), its own exhibit (Figure 6) and its own panel in the visual abstract.
3. The price-base error is corrected on a common 2012 base. The "post-crisis re-rating" is now scoped to offshore wind only; solar clears below AR6.
4. The six-hour carve-out is measured for the first time (Figure 5, Table 8): 0 day-ahead episodes in 2017-19, 10 episodes / 111 h in 2025.
5. Referee expectations were tested against computation. Where a computed value contradicted a referee's expectation we report what we computed (per §9.8 of RESULTS.md), and where later verification showed the referee's instinct was closer to the truth than our first computation, we say so plainly (§1, first item).

One point was declined on integrity grounds (R1's preferred DSCR bridge), per the supervisor's binding adjudication in `ADJUDICATIONS.md` §A3. It is addressed in §4 below.

## 0a. Correction made after this referee round, disclosed here

An internal adversarial verification round (August 2026) found a unit error in the pipeline behind Section 6.1: the Elexon B1610 metered `quantity` field had been read as average power in MW and halved to obtain energy. The field is metered energy in MWh per half-hour settlement period, a unit fact pinned by the data's own ceiling (Seagreen's plant-level simultaneous maximum is 0.9977 of the half-hour energy cap implied by its 1,075 MW nameplate, with zero settlement periods above it in four years; Note A9(g) of the manuscript sets out the evidence). Every AR3 attributed volume and premium in £ million was exactly halved by the error; per-MWh figures, capture prices and indexed strikes are ratios of two halved quantities and were unaffected.

Consequences carried into this version:

- The vintage premium is £80.96 m, not the £40.5 m reported to this panel at Rev 3; that earlier figure is withdrawn. Seagreen (£37.85 m), not Dogger Bank A (£37.18 m), is the largest contributor.
- The earlier robustness statement, a bound of £40.5-66.4 m built from one-at-a-time sensitivities, is withdrawn and replaced by a programmatically derived specification envelope: across all 1,080 admissible combinations of the six computation conventions the total ranges £0 m to £242.28 m, with the stated-convention figure at the 39th percentile (Section 6.1, Table A8). The earlier bound was not retrievable from that space in either direction.
- Our Rev 3 reply to Referee 3's magnitude expectation overstated the gap by the same factor of two and is rewritten in §1 below, where we also acknowledge that the referee's scepticism about the size of our first figure was directionally right.
- The reply to Referee 2 in §3 stands with one qualification: R2's reproduction confirmed the internal arithmetic (text against CSVs against scripts), and that arithmetic was and is exact; the error lay in a unit constant inside the cleaning step, upstream of everything R2 could check from the processed data. The correction changes no capture ratio, no negative-hour count, no payment flow and no strike comparison, because the B1610 pull feeds only Section 6.1.

## 1. Where computation and referee expectation diverged

The pipeline independently recomputed every quantity for which a referee supplied an expected value (RESULTS.md §9.8), and we report what we computed rather than what was expected. On one item, the first of the four divergences below, the post-round correction of §0a moved our own number and partly vindicated the referee; the reply is rewritten accordingly rather than left standing as a rebuttal.

### R3 #M3(i): "the option was worth ≈£X bn to the vintage"

Computed: £80.96 m on the stated conventions. Our Rev 3 reply overstated the gap and is corrected here; R3's scepticism about our first figure was directionally right.

R3 proposed that quantifying the AR3 deferral premium would yield a figure "quoted in every subsequent policy discussion", suggesting a magnitude of "≈£X bn". We computed it from Elexon B1610 metered half-hourly output (891,880 rows, 20 BMUs) times the day-ahead price minus the CPI-indexed nominal strike. Our Rev 3 answer, £40.5 m, described as roughly two orders of magnitude below the speculation, was itself half the correct value because of the unit error disclosed in §0a; that answer and that characterisation are withdrawn. The corrected figure is £80.96 m (carve-out-adjusted £82.19 m; full observed merchant window £124.72 m), which is an order of magnitude below a "£X bn" magnitude rather than two. Across all 1,080 admissible combinations of the computation conventions the total ranges £0 m to £242.28 m (Table A8); even the top of that range remains well below £1 bn, so the substantive point stands, but on the corrected number and with the referee's instinct that our first figure was too small acknowledged as correct.

The reason the total is nonetheless far from billions is itself the finding, and it is in the paper (Section 6.1): most of the 5,454 MW has barely generated. Dogger Bank C has no registered BM Unit and has never generated; Sofia is a net importer (-0.3 GWh) while commissioning; Dogger Bank B began generating materially only in 2026. The premium is accruing, not banked, and the per-MWh premium (£17.8-29.7/MWh against indexed strikes of £56.89-61.35/MWh) is large.

We have followed R3's structural advice in full (lead with it, give it an exhibit, put it in the title) while reporting the measured number. We did not put a monetary figure in the title, because the realised-to-date premium is a growing quantity and would date the paper.

### R1 #M4: "the mechanical channel explains the level, not the trend; the intensity ratio is flat"

Rebutted for wind; confirmed for solar. R1's conclusion stands, but not for R1's stated reason.

R1 inferred from the flat negative-day intensity ratio (offshore 1.88, 1.63, 2.21, 1.93, 1.71, 1.63, 1.57) that a constant concentration cannot generate a widening discount. That inference does not hold, because the intensity ratio is a two-bin statistic defined on 1-28 days a year; it is not the concentration effect. We tested the claim with an exact identity across all ~365 days:

$$CR = \frac{1}{N}\sum_d r_d + N \cdot \mathrm{cov}_d(w_d, r_d)$$

Over 2019-2025 (2022 excluded), the covariance is emphatically not flat for wind: it falls from -0.034 to -0.071 (offshore) and -0.046 to -0.085 (onshore) while the price term is flat at ~0.985, so the concentration term, not the price term, does the moving. R1 is right about solar, where the concentration term moves the wrong way (+0.0045/yr) and the price term carries the decline; the decomposition table says so explicitly (Table 7). One presentation change was made at the internal verification round of §0a: our Rev 3 reply attached trend-share percentages to this split, and those percentages are withdrawn from the paper and from this reply, because the share is a ratio of two fitted trends whose denominator is small by construction and it is not stable across admissible estimation choices. The paper states the stable content only: the price term sits near 0.985 in every admissible cell while the concentration term moves.

R1's conclusion nonetheless survives, by a different route, and we have implemented it. Splitting the covariance shows the driver is a tightening output-price correlation, and `corr(w,r)` cannot separate "the fleet's profile became more concentrated on cheap days" from "the days the fleet generates on became cheaper because it generates" (the equilibrium cannibalisation channel). We therefore no longer call the trend mechanical anywhere. The paper says the decline "runs through the measured output-price covariance", and states the identification limit in Section 6.5 and Limitation (2). The word "mechanical" has been removed from the abstract, the introduction and the backdrop discussion of Section 6.5.

### R1 #M2 (part): "the six-hour-qualifying subset could be a small fraction of the all-hours count"

Rebutted. Computed: 50-70 % since 2022, the same order of magnitude.

We agree entirely with the substance of M2 (the two regimes must be counted separately; the negative-hours table at the round the referees reviewed measured the wrong one for AR2/AR3), and have implemented it: the episode table (Table 8) and Figure 5 now report qualifying episodes, hours, qualifying share and longest episode. But the speculation that the subset "could be a small fraction" is wrong. In 2025 it is 111 h of 168 h (66.1 %), and it has run at 50-70 % since 2022. The AR2/AR3 haircut is smaller than the AR4+ one but not a rounding difference, and the paper says so.

### R1 #M2 (part): "the haircut is now two orders of magnitude larger"

Not computable. The claim is dropped and not restated.

The qualifying count in 2017, 2018 and 2019 was exactly zero on the contractual day-ahead series, not "near zero". A ratio against zero is undefined, so no multiple exists. The paper now makes the defensible statement instead: the AR2/AR3 carve-out produced zero qualifying day-ahead episodes in 2017-2019, the years those deals were financed, and now triggers about ten times a year, costing 111 h in 2025. The zero is stated as series-specific in Section 6.6, because a half-hourly intraday index records qualifying runs in 2017 and 2019; the day-ahead series is the one the contracts settle against. We explicitly note in Section 6.6 that "the growth in this exposure has no finite ratio, and we make no claim of one."

---

## 2. Referee 1 (energy economist)

### Major points

M1(a) Price-base artefact in the cross-round narrative. Accepted and implemented in full. Section 6.3 is new and built on a common 2012 base using the deflator identified, not assumed, from DESNZ's dual-basis AR7 publication: 65.45/91.20 = 0.717654 and 64.23/89.49 = 0.717733, hence 0.717694. Independently corroborated by the CPI factor implied by our own settlement record for 2024 (1.391 against the DESNZ-implied 1.3934, agreeing to 0.17 %). Results: offshore £65.25 (+13.7 %, the only real re-rating); onshore £51.85 (+1.9 %, flat); solar £46.82 (-6.5 %, below AR6); floating £155.37 (+11.0 %, not the ~55 % implied). The V-shape claim is now technology-specific. Table A1 carries both bases. Figure 8 (new) shows the correction. We also fixed the pipeline's silent mislabel (`cw_strike_2012GBP_MWh` carrying AR7 rows in the 2024 base) and now emit an explicit `price_base` column; the paper notes this for anyone reusing the public file.

M1(b) 2012-real strikes compared against nominal prices. Accepted. Every such comparison is gone. The AR3 premium is computed against the CPI-indexed nominal strike, using an indexation path identified from contracts that did activate (median across 17-50 units/year, sd ≤ 0.028, validated against DESNZ to 0.17 %). Section 5 states: "Real strikes are never compared against nominal prices."

M2 The six-hour rule is never measured. Accepted; see §1 above for the two sub-claims we rebut. New computation, new episode table (Table 8: qualifying episodes, hours and longest run), new figure (Figure 5). Section 7.1 is re-anchored: AR2/AR3 exposure is now the episode count, AR4+ the all-hours count. Section 7.3's closing claim now uses 111 qualifying hours, not 155-168.

M3 Day-level ratio cannot support an hourly revenue-at-risk multiplier. Accepted; option (ii) taken. The sentence "weighting by the 1.6-2.2× intensity ratio roughly doubles the revenue-at-risk per negative hour" is deleted. Section 7.1 now states that we "stop short of converting our exposure counts into a per-hour revenue-at-risk multiplier: the intensity ratio is a day-level statistic, the carve-outs operate hour by hour, and the daily ratio does not identify generation in negative hours." Option (i), the fleet-level half-hourly out-turn cross-check, is stated as further work in Section 8. Limitation (3) records the bound.

M4 The mechanical channel. See §1. Conclusion implemented; stated evidence rebutted.

M5 AR4 "first vintage below market" rests on 258 GWh. Accepted in full, and the claim was also false. (i) The claim is corrected everywhere with the qualifier "at post-crisis price levels / in a normal-price year", because AR1 (-£49.60) and AR2 (-£79.81) were below their capture prices in 2022. (ii) Composition is now stated at every appearance: 100 % solar PV, 17 units, 257.9 GWh = 0.95 % of the 27,177 GWh fleet, with no onshore and no offshore; AR4's defining 6,994 MW of offshore wind has not entered settlement. New Table A5 decomposes the AR4 row. R1 expected "solar-dominated (plus some onshore)"; it is 100 % solar. (iii) "merchant capture price" is removed from the abstract; the abstract no longer uses the term.

M6(a) Physical-status claim evidenced for one unit only. Accepted. We cross-tabulated all fifteen Pre-Start contracts against REPD Q1 2026 (Table A4). Seagreen is the only AR3 plant REPD records as Operational; Dogger Bank A and B, Sofia and Dogger Bank C are all Under Construction. The abstract's "5,454 MW of operational or commissioning offshore wind is running merchant" is withdrawn as an overstatement, and Section 6.1 now says the contracts are dormant while the plants commission and generate at their own pace, noting that Dogger Bank C has no BMU and Sofia is a net importer.

M6(b) Deferral is a wasting asset; the institutional claim is uncited. Accepted, and R1 was right. This is the most valuable correction in the report. We located the primary source: DESNZ's AR7 reforms consultation (February 2025) defines the TCW as "the period during which a CfD generator is able to commission its project while maintaining the full value of its 15-year payment term" and states that if the project has not commissioned by the end of the TCW, "the 15-year payment term starts regardless and the project will receive less subsidy on a day-for-day basis as a result (this is known as 'contract erosion')". Section 3 now carries this with the citation, and Section 7.3 is reworked: the option is a wasting one, so the revealed preference is stronger ("these generators are spending contract term to buy merchant revenue"), exactly as R1 anticipated.

We went further on the institutional account. The AR8 consultation (December 2025) reveals why AR3 could do this at all: the Unilateral Commercial Operations Notice (UCON) was introduced at AR5 "to address market behaviour observed during AR4, which resulted in lost savings for consumers under the CfD payback mechanism". AR3 predates the mechanism. DESNZ was still tightening it in December 2025 to stop generators "delaying CfD start dates and operating on a merchant basis at elevated wholesale prices", noting that this retains "revenues that would otherwise have been returned to consumers under the CfD payback mechanism" — which independently corroborates our distributional argument in Section 7.3. Section 3's activation paragraph is no longer the only load-bearing passage without a primary source.

M7 Title and abstract over-promise on credit. Accepted; resolution (i) plus the A3-mandated measurement. Retitled (see §0). The abstract's "transmission into project credit risk" is gone; it now ends "We map these facts onto project-finance mechanisms without computing credit metrics." Section 7 is renamed "Implications for project finance" and §7.4 "Implications for credit analysis" (also R3 m11). On R1's preferred option (ii), the DSCR bridge, see §4 below.

M8(a) "First fleet-level account" too broad. Accepted. Deleted. The introduction now scopes each claim: first settlement-record-based capture series, first systematic academic vintage-level treatment, and explicitly "GB capture-price series are published routinely by commercial analysts, so the contribution here is provenance and reproducibility rather than the phenomenon."

M8(b) Van Steenberghe & Ovaere under-engaged. Accepted. They now have a dedicated subsection in Section 2 ("The nearest neighbour") drawing the boundary explicitly: they identify the behavioural response to the carve-outs (77-92 % for AR2 units in qualifying episodes; 69-83 % for market-based units in negative hours); we measure how often the rule triggers, the realised cash flows, the vintage cross-section, and whether the contract was started. We state the complementarity: their elasticity is the parameter that would convert our exposure counts into forgone volume, which we do not attempt because we do not observe counterfactual dispatch for units whose contracts never started. They are also cited in Section 7.1. We will re-check for the JAERE version at proof.

### Minor points

| # | Point | Action |
|---|---|---|
| 1 | IMRP "applied in settlement as a generation-weighted unit-day average" misdescribes the settlement calendar | Fixed. Section 3 now: "Settlement itself accrues per settlement period; the published settlement dataset represents each unit-day as a generation-weighted average of that unit's hourly reference prices, which is the payment-equivalent representation we use throughout." |
| 2 | Pots incomplete: offshore had its own pot from AR4 | Fixed in Section 3. |
| 3 | "never differ by more than 0.04" is 0.041 | Fixed: "never differing by more than 0.041". |
| 4 | "faster than linearly" convexity not established | Fixed. Section 7.2: "We do not characterise the growth as convex: five annual observations, one of them a lockdown year, do not establish a functional form." |
| 5 | "the fleet's own output makes those days negative" is causal | Fixed: now "This concentration is consistent with the negative-price literature's account of price formation [refs]; the ratio itself shows concentration, not causation." |
| 6 | -£99.01 MID minimum quoted but in no table | Fixed: Table 8 now carries a Min MID column for every year. |
| 7 | Figure 1 small-fleet solar plotted at full weight | Fixed in `code/04_figures.py`: pre-2025 solar is dashed and dimmed with an on-chart note; 2022 is annotated as the gas-crisis artefact. |
| 8 | [39] Frontier (undated web article) carries both carve-out rules | Improved. The AR4+ rule cites the 2020 amendments response; the milestone/TCW/erosion and UCON mechanics now cite the DESNZ AR7 and AR8 consultations. Frontier is retained only as secondary support for the six-hour rule description. |
| 9 | "revealed option value of delay" implies costless deferral | Fixed via contract erosion (M6b). The abstract now says "forgoing contract term day-for-day to do so". |
| 10 | Robustness against a published GB-wide capture index | Not done; we have no licensed access to a commercial index. Recorded as Limitation (1): "we have not benchmarked our series against a published GB-wide capture index." |
| 11 | Energy Economics uses author-year | Recorded in Note A9(f): conversion at submission. Highlights re-checked against the journal's length limit. |
| 12 | "1.4-2.1 times higher" wrong (2023 = 2.14) | Superseded by R2 M3: the full series is now reported and the range claim withdrawn. |

---

## 3. Referee 2 (econometrician)

We note with thanks that R2 traced every number in the results tables (Tables 2, 3, 4 and A1-A5, including the deferral premium by plant), re-derived several independently from the processed parquet, read all four scripts against the §5 definitions, and found no numerical error. All three major points concerned framing and sampling, and all three are implemented.

### Major points

M1 Cross-round "re-rating" is partly a price-base artefact. Accepted; identical to R1 M1. See §2 above. R2's expected values were all confirmed exactly: onshore ≈£51.8 → £51.85; solar ≈£46.8, below AR6 → £46.82 (-6.5 %); floating ≈£155, +11 % → £155.37, +11.0 %. The `cw_strike_2012GBP_MWh` mislabel R2 spotted is fixed at source.

M2 "1.6-2.2×" rests on years with 1-3 negative days. Accepted in full. R2's counts were confirmed exactly: 2019 = 1 negative day; 2021 = 3. Table A2 now reports `n_negative_days`, delta-method 95 % CIs and an adequacy flag (≥10 days) for every year. The headline is narrowed to the adequately sampled years: 1.573-1.984, i.e. "1.6 to 2.0", exactly as R2 predicted (≈1.57-1.98). We added the capacity-normalised (load-factor) ratio R2 suggested to address the within-year fleet-growth confound: 1.46-1.99, which moves the lower bound but not the conclusion. The solar range is likewise restricted to adequately sampled years (0.505-1.422), its old endpoints having been 2019 (one day) and 2020. Sections 6.6 and 7.1 carry the narrowed range; the rewritten abstract no longer cites an intensity range at all.

M2 suggestion: report the covariance identity. Accepted and implemented, and the exact decomposition of the capture ratio became a headline result (Section 6.5, Table 7, Figure 7). R2 was right that "the identity is the whole of it" while the intensity ratio is one manifestation; this is also what rebuts R1's M4 (see §1).

M3 "1.4-2.1 times higher" contradicted by the paper's own CSV; MID coverage undisclosed. Accepted in full. R2's ratios were confirmed exactly: 4.062 (2021), 3.023 (2022), 2.143 (2023). The full series is now reported in Section 6.6 and Table A6, with 2017-2019 stated as undefined (the MID went negative while the day-ahead did not). Coverage confirmed at 91.3-97.0 % for full years, exactly R2's 91-97 %; the paper now states in Section 4, in the captions of Figure 2 and of the episode table (Table 8), and in Limitation (6) that MID negative-hour counts are lower bounds.

### Minor points

| # | Point | Action |
|---|---|---|
| 1 | "0.0406", not "0.04" | Fixed: "0.041". |
| 2 | Figure 2 bar labels round-half-to-even | Already fixed in Rev 3 (`.1f` for MID bars). |
| 3 | Table 4 footnote confusing; cumulative includes 2016 | Fixed: footnote deleted; the cumulative sentence now reads "£12.2 bn by end-2025, including the partial year 2016". |
| 4 | AR1 strike £143.45 in 2024, exceeds £150 only in 2025 | Fixed: Section 6.4 now says "£198-204/MWh (Investment Contracts) and £143-153/MWh (AR1) over 2024-25". |
| 5 | "minima have deepened" is non-monotone | Fixed: "The deepest observations to date are ... ; the day-ahead minimum is not monotone (-£23.77 in 2024, -£32.17 in 2025)". |
| 6 | Convexity not established | Fixed (see R1 minor 4). |
| 7 | "merchant capture price" in abstract contradicts §6.1 | Fixed; term removed. |
| 8 | Figure 3 net label; Figure 4 partial-year markers and dashed line | Figure 3 caption now states the 2022 label is net of the below-axis payback. Figure 4 now uses open markers for 2026 and its caption says the dashed line's 2026 value is a partial-year mean. (We also found and fixed a latent bug: empty `partial_year` cells read back as NaN, so every Figure 1 marker had been rendering open, contradicting its own caption.) |
| 9 | Figure 2 caption should note SP coverage | Fixed. |
| 10 | "structural in the sense that it survives" | Fixed: "has so far survived". |
| 11 | Data availability needs a persistent public location | Fixed: the statement now commits to a public archive with a persistent DOI at submission, and to including the dated raw snapshots because LCCC updates daily and future downloads will not reproduce the manifest checksums. |
| 12 | Explain MID construction | Fixed in Section 4: "a volume-weighted index across the market index data providers and is used in imbalance pricing, so it is an intraday index rather than an intraday auction price". |

---

## 4. Referee 3 (editorial)

### Major points

M1 Reframe the contribution; abstract is a data inventory and over-long. Accepted in full. The abstract is rewritten at well under its previous length, leads with the economic question rather than row counts, and puts the AR3 finding first. "110,639 unit-days" is gone from the abstract. The introduction now opens on R3's suggested hook, sourced: Regulation (EU) 2024/1747 makes two-way CfDs the required form for direct price support for new wind, solar, geothermal, reservoir-less hydro and nuclear concluded on or after 17 July 2027, so a realised record of how one behaves is evidence every EU market will need. The four measurement questions are replaced by three design questions (does the two-sided obligation bind; do the carve-outs bite; is the option exercised).

M2 Retitle. Accepted in full. Both objections are met: "Credit Risk" is removed (the paper computes none) and "Renewables Fleet" becomes "CfD Portfolio" (every ratio is computed on the CfD fleet). The new title also names the two other measured objects. "When the Wind Pays Back" is kept, as R3 recommended.

M3 Compute at least one credit-relevant magnitude, or cut §7 by half. Accepted via option (i), per binding adjudication A3. The AR3 deferral premium is computed from metered output: £80.96 m on the stated conventions, corrected per §0a (see §1 for the magnitude discussion and the withdrawal of our earlier figure). It is now Section 6.1 with its own figure.

Option (ii), carve-out revenue-at-risk by vintage, is declined on identification grounds, and this is R1's M3 point: the intensity ratio is a day-level statistic and cannot bound generation in negative hours. Producing that number would require an assumption we cannot support from the settlement panel. We report the exposure inputs instead (Table 8, Table A2) and state the gap as further work.

R1's preferred DSCR bridge is declined, per `ADJUDICATIONS.md` §A3: it requires assumed capital structures, which are not measured. `ADJUDICATIONS.md` §A3 permits it only as an explicitly labelled illustrative sensitivity with every assumption sourced, and directs omission if it cannot be built on defensible assumptions. It cannot: gearing, tenor and cover ratios for GB CfD SPVs are not in any open source we hold, and inventing a "representative project" per vintage would put fabricated numbers next to measured ones in a paper whose entire claim is that everything is computed. The programme's no-fabrication rule outranks a stylistic preference. §7 has not been cut by half, but the results section now runs at well over twice the length of the implications section because the results grew, which addresses the structural concern behind M3.

M4 The composition objection: is the decline a market phenomenon or an entry artefact? Partially accepted; addressed by a different and stronger route. R3 asked for a balanced panel of units live since ≤2018. We did not run that cut; instead the covariance decomposition (Section 6.5, Table 7, Figure 7) addresses the underlying question more directly, by showing where the decline comes from for wind: the concentration term of the decomposition does the falling while the price term is flat at about 0.985 (no percentage share is attached to the split, per the verification round of §0a). Crucially, it also shows what the balanced panel could not: that `corr(w,r)` cannot separate profile change from price response. That identification limit applies to a balanced panel too, so the cut would not have secured "the market interpretation" as R3 hoped. We now claim only that the decline runs through the measured covariance, and Limitation (2) states the limit. The heading "the cannibalisation record" is gone; Section 6.5 is "The backdrop: capture prices and where the decline comes from".

M5 Engage Van Steenberghe & Ovaere; scope all "first" claims. Accepted in full. See R1 M8. On the practitioner literature, R3 is right that this was a hostile-referee risk: the paper now states in Section 2 that AR3 non-activation is known in practitioner commentary, citing Turver (November 2025), who reported that Seagreen and the Dogger Bank projects had not activated their CfDs and were operating at merchant rates. Our contribution is scoped to the measurement, the bound, and the institutional explanation. Commercial capture-price series are acknowledged in the same paragraph.

M6 The AR4 moneyness contradiction. Accepted; the claim was false. See R1 M5. Corrected in the abstract and the introduction, and the correction is admitted openly in the composition discipline paragraph of Section 6.2 ("an earlier draft of this paper did so. That claim is false on the paper's own table").

### Minor points

| # | Point | Action |
|---|---|---|
| m1 | "times more" overstates by one unit | Fixed throughout. Section 6.6: "wind fleets generate 1.6 to 2.0 times as much per day ... which is 60-100 % more, not '1.6 to 2.2 times more'". Abstract and highlights corrected. |
| m2 | Visual abstract "9-11 %" vs text "8-12 %" | Fixed; the visual abstract now reads 8-12 % by 2024-26, matching the text, and its panel/year scoping is stated in the footer. |
| m3 | Figure 1 solar at full weight; annotate 2022 | Fixed in figure code (see R1 minor 7). |
| m4 | Embedded titles in PNGs are Elsevier non-compliant | Fixed: all eight figure titles stripped from `code/04_figures.py`; captions live in the manuscript. Panel labels in Figures 7-8 are retained as panel identifiers. |
| m5 | Figure 4: add the AR3 ghost; AR6 single dot | Fixed: Figure 4 now shows a shaded band at the indexed strike AR3 would have carried (£57-61/MWh, endpoints from `ar3_premium_by_plant.csv`) labelled "AR3: awarded 2019, never activated". AR6 is labelled. |
| m6 | 5,454 MW is contracted, not nameplate | Fixed. Abstract: "5,454 MW of contracted capacity". Section 6.1 has a dedicated paragraph, "The capacity is contracted, not physical", noting the merchant plant capacity behind the contracts is larger, as R3 observed. |
| m7 | Baseline sensitivity (time-average vs demand-weighted) | Not computed; recorded as Limitation (8). |
| m8 | Keywords: cut to six | Fixed: six keywords; "renewable energy" cut, "real options" added. |
| m9 | Highlights: reorder, bullet 4 packs two facts | Fixed: AR3 is now bullet 1; all five bullets re-checked against the length limit. |
| m10 | Re-check [13], [47]; [39] date; arXiv DOI | Done in the prior verification round ([39] → n.d./c.2020 with access date; arXiv DOI added). JAERE and arXiv versions to be re-checked at proof. |
| m11 | "Summary for practitioners" heading | Fixed: "Implications for credit analysis". |
| m12 | H1-2026 partial flag at every mention | Fixed: the abstract no longer cites 2026 figures; every 2026 mention in the body carries "partial" or an asterisk, and Limitation (10) states all 2026 statements are to mid-July. |

---

## 5. New computations in this revision (Rev 3)

| Computation | Output | Answers |
|---|---|---|
| AR3 deferral premium from Elexon B1610 metered output | `ar3_premium_by_plant.csv`, `ar3_premium_by_plant_year.csv`, Figure 6 | R3 M3, A3 |
| Six-hour consecutive negative episodes | `six_hour_episodes.csv`, `negative_episodes_all.csv`, Figure 5 | R1 M2 |
| Price-base correction on a common 2012 base | `auction_strikes_by_round.csv` (new `price_base` column), Figure 8 | R1 M1, R2 M1 |
| Exact capture-ratio decomposition | `mechanical_decomposition.csv`, Figure 7 | R1 M4 |
| Intensity-ratio sampling, CIs, capacity normalisation | `negative_exposure.csv` (new columns) | R2 M2 |
| Intraday ratio and MID coverage | `intraday_ratio.csv` | R2 M3 |
| AR4 composition | `ar4_composition.csv` | R1 M5, R3 M6 |
| CPI indexation path from activated contracts | `indexation_path_by_year.csv` | R1 M1(b) |

## 6. Notes for the supervisor: RESULTS.md presentation slips, since corrected

Three presentation slips in RESULTS.md were flagged in the first version of this letter; none affected a conclusion, and all three are now corrected in RESULTS.md Rev 4. (a) The stale 2026 partial-year cells in §(i)-(iv) were refreshed to the regenerated CSV values (baseline £93.07; AR4 2026 gap -£18.16 on 522.0 GWh, per RESULTS.md §9.7 and `ar4_composition.csv`); no full-year figure was affected. (b) Seagreen's attributed output is displayed at the one decimal place used for the rest of its table, matching `ar3_premium_by_plant.csv` (now 1,375.9 GWh under the corrected unit of §0a). (c) The 2021 offshore intensity-ratio CI lower bound is displayed as the CSV-correct 1.97 (delta-method, `negative_exposure.csv`), consistent with Table A2 of the manuscript; this is an inadequately sampled year (three negative days, flagged "no") and feeds no headline, and the point estimate 2.214 and upper bound 2.45 were unaffected.
