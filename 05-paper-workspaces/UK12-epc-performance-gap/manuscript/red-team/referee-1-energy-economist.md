# Referee Report — Energy Economics

**Manuscript:** "Does the Label Lie? Modelled Energy Ratings, Metered Reality, and the Measurement Base of Green Credit"
**Referee:** 1 (energy economist; building energy performance, energy demand, economics of efficiency policy)
**Date:** 16 July 2026

**Recommendation: REJECT** (in its present form and present design). See the closing section — I distinguish carefully between "this paper" and "the paper the authors are now in a position to write," and my recommendation to the editor is not the same as my advice to the authors.

---

## 0. Summary of my position

The paper asks a question that deserves an answer in this journal: does the instrument on which green mortgages and the 2030 rental mandate are built actually track the energy costs it is supposed to proxy? The writing is disciplined, the pipeline is genuinely reproducible, the honest-limits register is better than most submissions I see, and the independent audit is a credit to the authors.

None of that saves the paper, because I was able to break its three headline claims using the authors' own processed panel (`data/processed/la_panel.csv`) in under an hour. Specifically:

1. The near-zero cross-area correlation (r = 0.019) — the paper's central claim — **is an artefact of off-gas areas and one outlier the paper itself calls an artefact.** Restrict to on-gas local authorities and it rises to r = 0.57. Condition on the gas-meter share and the label's coefficient on metered consumption is **+0.298 (SE 0.045, p = 2.4e-11)**. The label carries a strong, highly significant cross-area signal. The paper's title question is answered "no" by the paper's own data.
2. **The paper's own alternative label measure refutes the abstract.** `share_EFG_recent` — sitting in the authors' panel, used in their own robustness table — correlates with metered consumption at **r = −0.436**. That is not "almost no cross-area signal." It is a substantial signal that the paper never reports.
3. **Figure 2 contains no information about the label at all**, because its denominator is constant within local authority. The "gap gradient" is arithmetically the metered-consumption gradient divided by a within-LA constant. It cannot distinguish prebound from "deprived neighbourhoods have smaller dwellings." Calling it "the prebound pattern at national scale" is not supported.
4. **The distress contrast — the paper's only genuinely novel limb — does not survive region fixed effects.** The label coefficient on mortgage claims falls from −0.053 (p = 7e-04) to **−0.007 (p = 0.63)**; on repossessions from −0.323 to **−0.084 (p = 0.22)**.

Items 1–4 were **all missed by the independent audit** (`audit/AUDIT.md`), which is otherwise careful. The audit verified that the pipeline reproduces and that the *level* of the gap is not a denominator artefact. It never tested whether the *pattern* claims — which it explicitly certified as "artefact-proof" (§2.4) and told the authors to lead with (§9.1) — survive the obvious confounders. They do not. The audit's central reassurance is wrong, and the manuscript has built its abstract, highlights, discussion and conclusion on it.

I want to be clear that I am not accusing anyone of bad faith. The audit asked "can mismatched denominators create the 0.652?" and correctly answered no. It did not ask "can the fuel mix create the 0.019?" — and the answer to that is yes.

---

## 1. Is the gap news? (Blunt, as requested)

**As a measurement paper: no, and the paper's data are worse than the incumbent's.**

The prebound effect (Sunikka-Blank & Galvin 2012) and the performance gap (de Wilde 2014; Majcen et al. 2013) are among the most replicated findings in building science. The paper concedes this and rests its claim to novelty on three planks: (i) national scale, (ii) open data, (iii) the credit/underwriting join.

Plank (i) does not survive contact with the paper's own reference [11]. Few et al. (2023) compared EPC-modelled and metered energy use **at certificate level**, dwelling by dwelling, with actual smart-meter data, and found over-prediction concentrated in the worst bands. That is the same finding, at a strictly better unit of observation, already published. This manuscript replaces Few et al.'s matched dwelling-level comparison with a product of two local-authority means, one of which (certificate floor area) is a selected flow. "National scale" is not an upgrade when the price of scale is that you can no longer match a dwelling to its own meter. **A census of areas is not more informative than a sample of dwellings when the object of interest is a dwelling-level discrepancy.** Section 5.3's phrase "reproduced across 33,755 neighbourhoods" invites the reader to count neighbourhoods as if they were independent replications of a certificate-level test. They are not; see MAJOR 2.

Plank (ii), open data, is a virtue of the *pipeline*, not a contribution to knowledge. This journal does not award novelty for the licence terms of the input.

Plank (iii), the credit join, is the real claim, and I agree it would be a contribution to *Energy Economics* if it held. It is also the only part of the paper that is not a re-run of known building science. It is the part that breaks under a region dummy (MAJOR 3). So the paper's contribution rests entirely on its least robust limb.

**Verdict on novelty:** as constructed, this is a re-run of established building-science results with a finance framing bolted on, where the framing is the only new part and it does not survive routine specification checks. That is not an *Energy Economics* paper.

---

## MAJOR POINTS

### MAJOR 1 — The r = 0.019 headline is a fuel-mix artefact. The paper's central claim is false as stated. *(missed by the audit)*

This is the finding that decides the paper. The abstract, Highlight 1, §5.1, §6.1 and the Conclusion all rest on: "EPC-modelled and metered consumption are essentially uncorrelated across areas (r = 0.019)... the label carries almost no cross-area signal for realized energy use."

Computed from `la_panel.csv`, 2024:

| Sample | n | Pearson r | Spearman |
|---|---|---|---|
| All LAs (the paper's headline) | 318 | **0.019** | 0.102 |
| Excluding Isles of Scilly | 317 | **0.063** | 0.112 |
| Household-weighted | 318 | **0.103** | — |
| Gas meters ≥ 70% of electricity meters | 284 | **0.388** | 0.340 |
| Gas meters ≥ 85% | 199 | **0.569** | 0.541 |
| Gas meters ≥ 90% | 125 | **0.616** | 0.675 |
| Intensity basis, gas ≥ 85% | 199 | **0.435** | — |

And the regression that settles it — metered kWh/hh on modelled kWh/dwelling, both z-scored, controlling for the gas-meter share, 318 LAs, HC1:

> **β_modelled = +0.298 (SE 0.045, p = 2.4e-11)**, β_gas-share = +0.812

The mechanism is not subtle and the paper already knows it: `corr(gas_share_meters, metered_kwh_per_hh) = 0.710`. In off-gas areas the numerator of the gap ratio is **measuring the wrong thing** — households burning oil, LPG, solid fuel or bottled gas appear in the panel as if they consumed almost nothing, because no meter records their heating fuel. The EPC, by contrast, models their actual heating system correctly. So off-gas areas are precisely the areas where modelled and metered *must* diverge for reasons that have nothing to do with the label's accuracy. They inject exactly the noise that drives r to zero.

**The paper already ran the on-gas restriction and reported the wrong statistic from it.** Appendix Table A4 restricts to on-gas LAs and reports the **median gap ratio** (0.693, 0.700). It never re-runs **the correlation** on the same restricted sample — the one statistic the restriction was needed for. Had it done so, r = 0.569 at the 85% threshold would have appeared, and §5.2's assertion that "the pattern claims are invariant to all of the above" would have been visibly false. The robustness check was performed and then pointed at the claim that didn't need it.

This is not a level nuisance that a sensitivity band absorbs. It inverts the paper's thesis. Conditional on fuel mix, **the label is informative about realized consumption**, at a magnitude (β ≈ 0.30) that no lender would call noise.

**What I require:**
- Report the correlation on the on-gas samples in the main text, not the median.
- Report the fuel-mix-conditioned regression above.
- Delete "the label carries almost no cross-area signal for realized energy use" from the abstract, Highlight 1, §5.1, §6.1 and §8, or restate it as the conditional claim the data support.
- If the authors wish to retain an unconditional near-zero correlation as a *descriptive* fact about naive area-level use of the label, it must be presented alongside the conditional result and explicitly attributed to off-gas measurement error, not to the label.

**Fixable with property-level data? NO — and this is important.** The defect is on the *metered* side. The bulk register gives you better certificates; it does not give off-gas households a gas meter. This confound survives every EPC-side improvement. It is addressed only by restricting to on-gas areas (whereupon the finding reverses) or by modelling off-gas fuel use explicitly. **This one is fatal to the claim as written regardless of the new data.**

### MAJOR 2 — Figure 2 and the deprivation gradient contain zero information about the label. *(missed by the audit)*

§4.4 defines, for LSOA *i* in local authority *a*:

> gap(i) = LSOA metered kWh per household ÷ **modelled kWh per dwelling of its local authority**

The denominator does not vary within *a*. Therefore, for any two LSOAs in the same local authority, their gap ratios stand in **exactly** the same proportion as their metered consumptions. Figure 2's decile gradient is the metered-consumption gradient rescaled by a within-LA constant. It is not a gradient in the discrepancy between model and meter, because the model does not vary across the neighbourhoods being compared.

The authors' own Appendix Table A3 makes this transparent: the 2024 gap ratio runs 0.602 → 0.830 (a factor of 1.379) and metered consumption runs 11,540 → 17,081 kWh/hh (a factor of 1.480). Those are the same fact reported twice, and the small residual difference is composition across LAs, not label accuracy.

Decomposing the metered gradient from the LSOA panel (2024, England):

| IMD decile | gas/gasmeter (kWh) | elec/meter (kWh) | metered/hh (kWh) |
|---|---|---|---|
| 1 (most deprived) | 9,698 | 2,876 | 11,540 |
| 10 (least deprived) | 14,135 | 3,729 | 17,081 |

Deprived neighbourhoods consume less gas *and* less electricity per meter. That is entirely consistent with a world in which **every EPC in England is perfectly accurate** and deprived neighbourhoods simply contain smaller dwellings with fewer occupants. Household size and dwelling size are the first-order determinants of residential energy expenditure — the paper's own reference [43] (Longhi) says exactly this, and §2.3 now cites it correctly.

§4.4 concedes the point ("it conflates dwelling size with behavioural shortfall, and we state it as an area-level pattern, not a household prediction error"). But the abstract says "this is the prebound pattern at national scale"; §5.3 says "This is the prebound pattern [7] measured against the deprivation distribution of an entire country"; Highlight 3 and §8 repeat it. **A caveat in the methods does not license the opposite claim in the abstract.** The prebound effect is defined as a discrepancy between a dwelling's own calculated rating and its own consumption. Figure 2 cannot see that quantity. It should not be described in its language.

The on-gas restriction offered in §5.3 (0.603 → 0.831) does not rescue this. It removes off-gas measurement error from the metered gradient; it does not introduce any label variation into the denominator. The confound is arithmetic, not statistical.

**What I require:** either compute a genuine sub-LA modelled figure (see below) and re-do Figure 2 properly, or delete every characterisation of Figure 2 as prebound, as a performance gap, or as label overstatement, and report it as what it is: a metered-consumption gradient by deprivation, which is well known and not a contribution.

**Fixable with property-level data? YES — completely, and this is the single highest-value use of the new register.** With per-property `total_floor_area` and UPRN you can aggregate certificates to LSOA and build an LSOA-level modelled denominator. Figure 2 then becomes a real test of whether the model–meter discrepancy is socially graded — which is the paper's most interesting hypothesis and one it currently cannot address at all. **Do not defend Figure 2. Recompute it.**

### MAJOR 3 — The distress contrast does not survive region fixed effects. *(missed by the audit)*

The abstract, Highlight 4, §5.4, §5.5, §6.1 and §8 lead with: "conditional on income deprivation and tenure exposure, worse-labelled areas record fewer court possession actions."

England LAs, 2024/2025, WLS (weights = Census households), HC1, income deprivation controlled throughout, region = the 9 MoJ/ONS regions carried in the authors' own MoJ source file:

| Specification | Label β (p) | Meter β (p) | R² |
|---|---|---|---|
| Mortgage claims /1,000 hh — **paper's Table 3 spec** | −0.053 (7e-04) | +0.133 (1.8e-17) | 0.363 |
| Mortgage claims /1,000 hh — **+ region FE** | **−0.007 (0.63)** | +0.139 (6.5e-17) | 0.464 |
| Mortgage claims /1,000 hh — + region FE + mortgaged share | **+0.024 (0.11)** | **+0.060 (0.005)** | 0.556 |
| Mortgage claims /1,000 **mortgaged** hh — + region FE + share | **−0.035 (0.60)** | +0.284 (0.003) | 0.595 |
| Landlord claims /1,000 hh — + region FE | **−0.319 (0.011)** | +0.405 (1.5e-04) | 0.764 |
| Repossessions /1,000 hh — + region FE | **−0.084 (0.22)** | +0.230 (7e-04) | 0.563 |
| Fuel poverty — + region FE | +0.663 (1.3e-15) | −0.365 (6e-06) | 0.737 |

Read the label column. The paper's headline negative label association on **mortgage claims** is −0.007 with p = 0.63 once regional composition is absorbed — it is gone. On **repossessions** it falls from −0.382 to −0.084, p = 0.22 — gone. On **landlord claims** it survives but collapses to roughly a quarter of the reported magnitude (−1.171 → −0.319). The paper's Table 3 negative label coefficients are, to a first approximation, a between-region composition effect: London and the North have both distinctive certificate books and distinctive possession rates, for reasons the paper does not model.

The meter coefficient is the more robust of the two, and I want to give the authors credit for that — it survives region FE on every outcome. But it also attenuates by more than half on the headline outcome once both region and tenure enter (+0.133 → +0.060). "The meter dominates outright" (§5.4) overstates a coefficient that loses over half its magnitude to two standard controls.

There is a further problem with the mortgage result the authors should confront rather than finesse. Table 4's preferred specification (per 1,000 mortgaged households + mortgaged-share control) has the tenure term entering at **−0.610** while the metered coefficient jumps to **+0.453** — a sign flip and a threefold jump relative to the neighbouring specification. When a control that is mechanically part of the denominator enters with a large negative coefficient and triples the regressor of interest, the specification is not "restoring the full contrast" (§5.4); it is unstable. The honest reading of Table 4 is that the per-mortgaged-household result is fragile: uncontrolled it is p = 0.051, controlled it is p = 4e-06 with a suspicious tenure coefficient, and with a region dummy added it is p = 0.003 with a coefficient (+0.284) between the two. The manuscript reports the two extremes and interprets the convenient one.

**What I require:** region fixed effects in every distress specification in Tables 3 and 4, reported in the main text, not an appendix. If the label result is a regional composition effect, say so. The abstract claim about worse-labelled areas recording fewer possession actions must be withdrawn for mortgage claims and repossessions.

**Fixable with property-level data? PARTIALLY.** Region FE is a specification fix, available now. But the register's **tenure field + UPRN** would let the authors abandon the Census-share proxy entirely and match certificates to the actual tenure of the actual properties — a materially better design than controlling for a share. The Census-share tenure proxy is fixable-with-data; the region confound is fixable-with-a-dummy and should have been.

### MAJOR 4 — Primary versus delivered energy is never addressed, and it is decisive. *(missed by the audit)*

The paper compares SAP `ENERGY_CONSUMPTION_CURRENT` (modelled) against metered gas + electricity kWh (delivered). The word "primary" does not appear anywhere in the manuscript, RESULTS.md, or the audit.

This is a startling omission, because the paper's own reference [11] is titled: *"The over-prediction of energy use by EPCs in Great Britain: A comparison of EPC-modelled and metered **primary energy use intensity**."* Few et al. converted metered energy to a **primary** basis precisely because they judged the EPC figure to be on that basis. This manuscript cites that paper five times as its certificate-level microfoundation and does not perform, or discuss, the conversion its title advertises.

I checked the MHCLG domestic EPC data dictionary during this review. The current definition reads:

> "An estimate of the energy currently used to heat, light, and provide hot water over a year. Measured in kilowatt hours per square metre per year (kWh/m²/year)."

That confirms the scope (heat/light/hot water — consistent with §4.2) and the units, but it is **silent on the delivered-versus-primary basis**, and the earlier Open Data Communities glossary for the same field was, to my recollection, explicit that the figure is displayed on the EPC as *primary* energy per square metre. I could not re-retrieve the archived glossary during this pass, so I state this as an unresolved question rather than a finding — **but the burden is squarely on the authors**, and it is not a burden they can discharge by argument.

Why it is decisive rather than a level nuisance:

- If the modelled side is primary and the metered side is delivered, the modelled figure is inflated by roughly the fuel-weighted primary energy factor. With PEFs around 1.5 for grid electricity and near 1.05 for mains gas, a typical dwelling's modelled figure is inflated on the order of 10–15% relative to delivered — which eats a meaningful slice of a 35% gap before any behavioural interpretation begins.
- Far worse for this paper: **the inflation factor is a function of the dwelling's fuel mix**, and therefore varies systematically across areas. That means it contaminates not only the level but the **cross-area correlation** — the paper's headline. It compounds MAJOR 1 rather than sitting beside it.
- The entire §4.3 / Table A2 bounding exercise is conducted on the assumption that the two sides are on a common energy basis. If they are not, the band is not a band, and the audit's "no construction reaches parity" reassurance is void.

**What I require:** an unambiguous, cited determination of whether `ENERGY_CONSUMPTION_CURRENT` is delivered or primary energy, from SAP/RdSAP documentation, not inference. If primary, the entire comparison must be reconstructed on a common basis (or the metered side converted, as Few et al. did) and **every number in the paper recomputed**. This must be settled before anything else in the paper is worth reviewing.

**Fixable with property-level data? NO — it is a definitional question, not a data question.** The register will not answer it; the SAP specification will. But note that if the answer is "primary," the property-level route is the only tractable one, because the conversion is fuel-specific and needs per-property fuel data.

### MAJOR 5 — The "label" variable is majority a floor-area variable, and the floor area is a selected flow.

The modelled variable is I(a) × A(a). Decomposing its cross-area variation (2024, logs, 318 LAs):

- var(log modelled) = 0.02211; var(log A) = 0.01259; var(log I) = 0.00967; 2·cov = −0.00015
- **57% of the variance of the paper's label variable comes from mean certificate floor area; 44% from modelled intensity.**
- corr(mean floor area, modelled kWh/dwelling) = **0.734**
- corr(mean floor area, metered kWh/hh) = **0.086**

So the horizontal axis of Figure 1 is, more than anything else, a *certificate floor-area* axis — and certificate floor area is the mean size of dwellings that happened to be **sold, newly let or newly built** in that area during 2020Q1–2024Q4. Whether that tracks the area's actual stock is an assumption the paper never tests, and transaction selection on dwelling size is exactly the kind of thing that varies across areas (student-flat markets, second-home markets, new-build estates). A large part of the paper's finding may be "the size distribution of *transacted* dwellings does not predict the mean consumption of *all* dwellings," which is true, unsurprising, and not about EPCs.

On the Jensen/aggregation-order treatment specifically (§4.1, §4.3, Table A2): the between-cell analysis is competently done and I accept it (+0.02% nationally; corr(cell I, cell A) = −0.045; I reproduce corr(I, A) = −0.024 across LAs). But the between-cell result is not the relevant one and the paper knows it — the within-cell certificate-level covariance is where the bias lives, and the paper handles it with a sign argument plus a bound at corr = −1. **A bound at the theoretical maximum is not an estimate.** Table A2's row (b′) is a number no one believes, included to show that even an absurd assumption doesn't reach parity. That was a reasonable move when the covariance was uncomputable. It is not reasonable any more.

**Fixable with property-level data? YES — completely and trivially.** With 23.5M certificates carrying per-property `total_floor_area`, E[I·A] is a one-line computation. The authors should **delete §4.1's three-part defence, delete Table A2 rows (b) and (b′), and report the actual number.** Everything the paper currently argues about Jensen becomes an arithmetic fact. The selection-on-transacted-dwellings problem (the more serious half of this point) is *not* fixed by the register — the register is still only certificated dwellings — but per-property data at least lets you characterise the certificated stock's size distribution against Census/VOA dwelling counts and show what you are selecting on.

### MAJOR 6 — The paper's own alternative label measure contradicts its abstract, and it is in their panel.

`la_panel.csv` carries `share_EFG_recent`, the share of certificates rated E–G. The authors use it in Appendix Table A5(a) as an alternative label. They never report its correlation with metered consumption. It is:

> **corr(share_EFG, metered kWh/hh) = −0.436** (Spearman −0.190), 318 LAs, 2024

An |r| of 0.44 is not "almost no cross-area signal for realized energy use" (abstract). It is a substantial association. The band composition of an area's certificate book predicts its metered consumption considerably better than the paper's constructed I × A variable does — which is itself strong evidence that **the problem is the construction, not the label**. When your bespoke measure of X is uncorrelated with Y but the off-the-shelf measure of X correlates at −0.44 with Y, the parsimonious conclusion is that your bespoke measure is bad.

Note the sign is negative: worse-labelled areas use *less* metered energy. That is a real, interesting, defensible finding — the label is informative about realized consumption, but with the *opposite* sign to the one green-mortgage underwriting assumes. **That is a better paper than the one submitted**, and it would be a genuine contribution to this journal. It is not the paper the authors wrote, because the "near-zero correlation" framing foreclosed it.

**What I require:** report this correlation. If the paper's thesis is that the label is uninformative, this number must be confronted in the main text, not left in a panel file.

**Fixable with property-level data? Not needed — the number already exists in their own output.**

### MAJOR 7 — The policy conclusions are overreach on the present evidence.

Taking the paper's claims at face value for a moment, the following go beyond what an ecological cross-section can support, and would go beyond it even if MAJORs 1–6 were resolved:

- §6.1: "If labels do not track realized energy costs across areas, then label-based risk differentials are more plausibly selection effects... than cash-flow effects." This does not follow. Guin et al. [5] is a **loan-level** study with borrower income and LTV controls. An area-level correlation — even a genuinely null one — cannot adjudicate a loan-level mechanism; that is precisely the ecological fallacy the paper cites Robinson [54] to disclaim in §4.6 and then commits in §6.1. The paper cannot invoke Robinson as a shield in the methods and ignore him in the discussion.
- §6.1: "a green supporting factor calibrated on labels would hard-wire a mismeasured input into capital requirements." Mismeasurement of *area-mean* consumption by a *certificate-flow aggregate* is not the same thing as mismeasurement of the collateral-level label that a capital rule would actually use.
- §8: "the label does not exactly lie, but it is close to uninformative about realized energy use." Refuted by the authors' own data (MAJOR 1, MAJOR 6).
- §6.3's proposal that the 2030 mandate should "admit metered-performance compliance" is a serious and interesting idea, and I would like to see it developed — but it currently rests on the label-vs-meter inversion in §5.3, which is a within-LA/between-LA artefact (the paper concedes at §5.3 that the between-LA gradient runs the *other way*, +0.0260, p = 0.0017, and then proceeds as though it did not).

**Does the paper threaten the risk case for green lending?** No — not as it stands. On its own evidence it cannot: the label turns out to carry cross-area signal (MAJOR 1), the label's negative distress association evaporates under a region dummy (MAJOR 3), and the design cannot speak to loan-level mechanisms in any case (Robinson). The abstract's "the findings imply that the risk case for green lending... rest[s] partly on a measure nearly orthogonal to realized energy costs" must be withdrawn. The honest claim available to the authors — that an area-level analyst using the label naively gets a materially different ranking than one using the meter — is smaller, true, and still worth saying.

---

## MINOR POINTS

**MINOR 1 — The abstract overstates the data actually used by a factor of 3.6.** The abstract and §1 say the analysis uses "MHCLG live tables, aggregating roughly 29.3 million lodged certificates." Summing `lodgements_recent` across the 318 LAs gives **8,162,916** certificates in the 2020Q1–2024Q4 estimating window (7,396,575 in the pre-window). 29.3M is the full-register count back to 2008, most of which is *not* used. Note also that 29.3M is, by coincidence, the same figure the audit reports for GB domestic **electricity meters** (§6) — the collision of these two quantities at the same number in adjacent documents is worth the authors checking they have not been transposed somewhere. Report the window's lodgement count.

**MINOR 2 — Isles of Scilly cannot be both excluded and in the headline.** §5.1 says it is "annotated and excluded from any interpretation." It is *in* the headline correlation: r = 0.019 with it, **0.063 without** — a factor of 3.3. A statistic that triples on the removal of a single observation the authors themselves call an artefact should not be the paper's headline number.

**MINOR 3 — The level "band" of 0.52–0.70 is not a band.** Its lower end (0.519) is a scope-corrected ratio; its upper end (0.698) is a denominator-corrected ratio. These are non-nested adjustments in *opposite* directions applied to different quantities. Presenting them as endpoints of an interval invites the reader to treat it as something like a confidence interval, which it is not — the scope-and-denominator-corrected figure is ≈0.67–0.71 (Table A2), and the "0.52" is not a lower bound on anything the paper wants to claim. Either report the jointly-corrected figure as the estimate, or present the adjustments as a decomposition table without the interval language.

**MINOR 4 — Does the levels band do the work claimed? Partly.** The band is honest about what it covers and the audit's bounding is competent. But it does the work only for the *level*, and the paper's own defence (§4.1, §5.2) is that the *patterns* are invariant to uniform rescaling. That defence is valid arithmetic and irrelevant, because the threats to the patterns (MAJORs 1–3) are **not uniform rescalings** — fuel mix, region and within-LA constancy are all area-varying. The band protects against the attack the paper anticipated, not the ones that land.

**MINOR 5 — The scope wedge is applied as a national all-fuel constant to area-varying quantities.** ECUK Table U3's appliances-plus-cooking share (20.4% in 2024) is a UK, all-fuel, national figure. The appliance share of a *given area's* metered energy varies with its electrification and dwelling mix. Applying a national scalar is defensible for the national ratio in Table 2; it is not obviously defensible if it is ever applied cross-sectionally. Confirm it is not, and say so.

**MINOR 6 — Weather correction is applied to one half of the numerator only.** §3.2 notes DESNZ gas is weather-corrected and runs mid-May to mid-May while electricity is calendar-year and unadjusted. The metered variable is therefore the sum of a weather-corrected mid-year series and an uncorrected calendar series. This is disclosed, which is good, but it is not merely a timing footnote: it means the numerator is internally inconsistent across fuels, and the inconsistency's magnitude varies with an area's gas share — which is the same axis as MAJOR 1. Quantify it.

**MINOR 7 — meters-per-household varies across areas and that is a cross-sectional problem, not a level problem.** §4.3 quantifies the 7.0% national meter-household wedge and treats it as a level adjustment. But second homes, voids and flat conversions vary enormously across areas (they are exactly why Isles of Scilly reads 0.200), so this wedge is heteroskedastic across the cross-section and contaminates the correlation, not just the mean. **Fixable with property-level data:** UPRN-matched certificates against Census/VOA give a per-area dwelling denominator that does not depend on meter counts.

**MINOR 8 — Table 2's 2019 row invites the misreading the audit already flagged.** The audit's correction #4 was accepted in the text (§5.1 now correctly explains that the window-matched gap is ~0.65 in both periods). But Table 2 still presents 0.763 for 2019 in the "Headline ratio" column against the fixed 2020–24 window, on the same footing as 2024's 0.652, with the window-matched 0.649 relegated to a note beneath. A reader scanning the table sees a gap that "widened." Put the window-matched figure in the table.

**MINOR 9 — Reference housekeeping.** `references/VERIFICATION-REPORT.md` carries the verdict "FIXES REQUIRED — G3 not passed" with 8 MISMATCH and 6 CLAIM-GAP. Checking the manuscript against it, the substantive fixes appear to have been applied — F2 (Sunikka-Blank 30% now correctly the sample average, §2.1), F5 (Billio now "provisional (modelled)", §2.3), F6 (Majcen occupancy now correctly "comparatively little", §2.1), F8 (Ferentinos now "across all tenures", §2.3), F9/U1 (Bell now *Economics Letters* and correctly cited for the null, §2.3), F10 (Longhi now "dwelling characteristics and especially household size", §2.3), F4 (Kaza 279–298), F1 (split into [1]/[2]), U3 (ONS FeatureServer URL). Hamilton appears dropped. So the manuscript is in better shape than its own verification report's headline verdict implies — but the report has not been re-run and its verdict line is stale. Re-run it and update the verdict, or an editor will read "G3 not passed" and stop there. **I note approvingly that F5 and F10 were real inversions and are now correct; the reference work here is above average.**

**MINOR 10 — §5.3's between-LA result undercuts the section it sits in.** The WLS of log gap on standardised IMD across 296 English LAs gives **+0.0260 (p = 0.0017)** — more-deprived LAs have *higher* gap ratios, the opposite of Figure 2's message. The paper reports this honestly (credit where due) and then describes it as confirming that the gradient "is a within-LA, between-neighbourhood phenomenon, which is exactly where fuel-poverty targeting operates." That is a rationalisation. Given MAJOR 2 — the within-LA gradient is arithmetically the metered gradient — the between-LA regression is the *only* one of the two that contains any label variation at all, and it points the other way. The paper's one specification that can actually see the label disagrees with its headline.

---

## Verdict on the comparability construction

**It does not survive — but the reasons that kill it are not the ones the paper defends against.**

The paper anticipated three attacks on the construction and prepared for all three: the scope wedge (§4.2, answered well — the wedge genuinely deepens the gap and the authors are right that it cannot explain it), the denominator (§4.3, quantified honestly), and Jensen/aggregation order (§4.1, competently bounded between cells). The audit certified all three. On those three, I largely agree with the authors: **the *level* of the gap is not a construction artefact, and the 0.65 is not obviously wrong.**

The construction fails on four things nobody checked:

1. **The metered side is not measuring energy in off-gas areas** (MAJOR 1) — and this alone accounts for the headline result.
2. **The modelled side may not be on the same energy basis as the metered side** (MAJOR 4) — unresolved, decisive, and fuel-mix-correlated.
3. **The modelled side is 57% a selected-flow floor-area variable** (MAJOR 5).
4. **The construction is not used at all in the deprivation analysis**, where the modelled denominator is a within-LA constant (MAJOR 2).

Point 4 deserves emphasis because it is the deepest one. The paper's central intellectual asset — the comparability construction, which §4.1 rightly calls "the paper's central object" and which the authors defend at length — **is not actually deployed in the paper's most-cited result.** Figure 2, the deprivation gradient, the "prebound at national scale" claim, and Highlight 3 all run on a denominator that does not vary across the units being compared. The construction is defended in §4 and then not used in §5.3. Whatever survives the defence of I(a) × A(a), Figure 2 does not benefit from it.

So: the levels band is fine and does roughly the work claimed *for levels*. The pattern claims — which the paper leads with, which the audit certified as "artefact-proof," and which are the entire estimand per §4.1 — are the ones that break. The paper has armoured the part that was not under threat.

**The honest summary:** the construction is adequate for estimating a national level (≈0.65, or ≈0.52 like-for-like) and inadequate for every cross-sectional claim the paper actually makes.

---

## What the authors should do (and why my advice differs from my recommendation)

I understand that the property-level EPC bulk register — 23.5M domestic certificates with per-property `total_floor_area`, tenure and UPRN — has become available to the authors since this draft was written. That changes my advice substantially, and I want to be explicit about it, because it changes *what the authors should do* rather than merely how they should defend what they did.

Marking each of my criticisms:

| # | Criticism | Status |
|---|---|---|
| MAJOR 1 | Off-gas fuel-mix confound drives r = 0.019 | **NOT fixable with the register** — defect is on the metered side. Fatal to the claim as written. |
| MAJOR 2 | Figure 2's denominator is a within-LA constant | **FIXABLE — compute LSOA-level modelled from per-property floor area + UPRN.** Highest-value use of the new data. |
| MAJOR 3 | Region FE kills the label distress result | **Specification fix (do it now).** The Census-share tenure proxy is separately **fixable** via the register's tenure field. |
| MAJOR 4 | Primary vs delivered energy | **NOT a data question** — resolve from SAP documentation. But if the answer is "primary," only the property-level route makes the fuel-specific conversion tractable. |
| MAJOR 5 | Product-of-means; I × A is 57% floor area | **FIXABLE — E[I·A] is directly computable.** Delete §4.1's defence and Table A2 rows (b)/(b′); report the number. The transaction-selection half is *not* fixed. |
| MAJOR 6 | share_EFG correlates −0.44 with metered | **Already in their own panel.** Report it. |
| MAJOR 7 | Policy overreach | Writing, not data. |

The pattern is stark. **The area-level design was a workaround for a data constraint that no longer binds.** Sections 4.1 and 4.3 and Appendix Table A2 exist entirely to argue around the absence of certificate-level floor area — an absence that has ended. A large fraction of this manuscript's methodological apparatus is now obsolete rather than wrong. §7's final paragraph already anticipates the property-level companion study and says the present paper's claims "are stated so as to remain valid alongside that extension." On my reading of MAJORs 1–3, they are not.

My honest editorial judgement: **this manuscript is superseded by the paper the authors can now write.** A certificate-level national census of 23.5M dwellings matched to LSOA metered data would (a) make the Jensen problem vanish, (b) make Figure 2 a real test of socially-graded prebound rather than a restatement of the metered gradient, (c) allow tenure to be observed rather than proxied, (d) permit fuel-specific primary/delivered reconciliation, and (e) constitute a genuine advance over Few et al. [11] — a national census rather than a research panel, which is the "scale" argument the present draft claims but cannot support. That paper would be a strong *Energy Economics* submission. Revising this one is, I think, a poor use of the authors' time.

I would add one caution. Even at property level, MAJOR 1 does not go away: off-gas dwellings still have no meter for their heating fuel, and any national certificate-to-meter comparison must either restrict to on-gas dwellings or model unmetered fuels explicitly. That is a design decision to make *before* running the property-level analysis, not a robustness check to bolt on afterwards. The same is true of MAJOR 4: settle the primary/delivered question first, because it determines what you compute.

---

## Recommendation

**REJECT.**

I do not reach this lightly, and I want the editor to understand what kind of reject it is. This is not a paper with nothing in it. The question is important and under-examined, the reproducibility is exemplary, the limits register is unusually honest, and the authors commissioned an audit and acted on it — behaviour I wish were more common. Reference accuracy, after the verification pass, is above average.

But the three claims in the abstract are, respectively: refuted by the authors' own data under an obvious control (MAJOR 1) and by their own alternative label measure (MAJOR 6); arithmetically incapable of showing what it claims (MAJOR 2); and non-robust to a region dummy (MAJOR 3). A fourth, decisive construction question is unaddressed (MAJOR 4). This is beyond what a major revision can repair, because the repairs point away from the paper's design rather than within it — and because the design's central constraint has just been lifted, making a revision of the area-level paper the wrong thing to build.

If the editor prefers to keep the authors in the process, I could support **major revision** conditional on all of: (1) the primary/delivered question resolved definitively before anything else; (2) the on-gas correlation reported as the headline and the fuel-mix-conditioned regression in the main text; (3) region FE throughout Tables 3–4; (4) Figure 2 either recomputed with a sub-LA modelled denominator or stripped of all prebound language; (5) the abstract, all five highlights, and §8 rewritten around what survives. My expectation is that a paper satisfying (1)–(5) is a different paper, with a different and more interesting thesis — that the label is informative about realized consumption *with the opposite sign to the one underwriting assumes* — and that the authors would be better served writing it at property level.

I would be glad to see that paper, and I would review it.

**Counts: 7 MAJOR, 10 MINOR.**

---
*Prepared independently. I have not read the other referees' reports. All quantitative claims in this report were computed by me from the authors' own `data/processed/la_panel.csv` and `lsoa_panel.parquet` and the raw MHCLG D3 file; the code is short and I will supply it to the editor on request.*
