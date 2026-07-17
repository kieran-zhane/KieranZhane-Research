# Supervisor adjudications

Where independent agents (auditors, reference verifiers, red-team referees) reach
conflicting conclusions, the supervisor resolves the conflict and records it here,
per [`PAPER-PROTOCOL.md`](PAPER-PROTOCOL.md). Agents are not told "who won" without
the evidence; the resolution must be checkable.

---

## A1 — Does BoE SWP 852 (Guin & Korhonen) have a published journal version?

**Date:** 15 July 2026 · **Affects:** UK-4, UK-11, UK-12

**Conflict.** Three independent reference-verification agents disagreed:

| Verifier | Conclusion |
|---|---|
| UK-4 | Published version **exists**: Guin, Korhonen & Moktan (2022), *Economics Letters* 213, 110320 — "abstract states the manuscript's exact claim" |
| UK-11 | Published version **exists**: same article — "abstracts are near-verbatim … Moktan added as third author on publication" |
| UK-12 | **No journal version exists** — "checked across four sources"; keep SWP 852 |

**Supervisor resolution: the published version EXISTS.** UK-12's verifier is
incorrect on this point. Verified independently:

- **BoE SWP 852** (Guin & Korhonen, 2020), *Does energy efficiency predict mortgage
  performance?* — unique micro-level UK residential mortgage dataset; finds mortgages
  against energy-efficient properties are less frequently in payment arrears.
  (SSRN 3532373.)
- ***Economics Letters* 213 (2022), 110320** — Guin, Korhonen & **Moktan**, *Risk
  differentials between green and brown assets?*, DOI `10.1016/j.econlet.2022.110320` —
  same unique micro-level UK dataset, same arrears finding, explicitly robust to
  borrower income and LTV. Indexed on RePEc/EconPapers/EconBiz/ScienceDirect; LSE
  Research Online lists it under Moktan's authorship.

The retitling (working paper → published article) is why a title-based search returns
nothing; this is the likely cause of the false negative.

**Consequence.** The *Economics Letters* article is the primary citation of record for
the arrears finding in **all three papers** (standing journals-over-websites policy).

**Carve-out.** UK-12's verifier separately confirmed, verbatim from the SWP 852 PDF,
a **selection caveat** that UK-12 relies on. Economics Letters articles are ~5 pages,
so working-paper-only material is plausible. Therefore: cite the published article as
the paper of record; SWP 852 may additionally be cited **only** for material that
genuinely appears solely in the working paper, and must be labelled as the
working-paper version when so used.

**Cross-check that agreed.** UK-4 and UK-12 verifiers independently derived the same
correction to the Kaza et al. (*Cityscape*) page range — **279–298** — by different
methods. Adopted.

---

## A2 — Em dashes inside published reference titles

**Date:** 16 July 2026 · **Affects:** all papers · **Raised independently by:** the UK-4,
UK-7, UK-8 and UK-11 copy-editors

**Conflict.** The house language standard requires zero em dashes. Some cited works have
an em dash inside their *published title*, e.g. Rosenow (2012) "Energy savings
obligations in the UK — a history of change"; the BIS FSI Insights title; a gov.uk
document title. Reproducing the title exactly conflicts with the standard; changing it
touches the reference list.

**Supervisor resolution: convert the glyph, never the words.** In a reference title,
replace the em dash with an en dash (or, where the dash functions as a subtitle
separator, a colon). Authors, year, title wording, journal, volume, pages, DOI and URL
must be untouched. Rationale:

1. Dash normalisation in titles is standard practice across house styles (several
   publishers set these titles with an en dash or colon themselves — the BIS FSI title
   is in fact published with an en dash).
2. The citation remains unambiguously resolvable: the DOI/URL is the identifier, and no
   word changes.
3. The alternative (an em-dash exemption for the reference list) would leave the
   standard unmet on a technicality with no gain in accuracy.

All four agents independently reached this resolution and flagged it rather than acting
silently. Ratified as programme policy; no further per-paper adjudication needed.

**Not covered by this ruling:** en dashes in numeric/date ranges (2021–24, pp. 279–298),
compound author names (Callaway–Sant'Anna), the rural–urban classification, and Unicode
minus signs in negative values (−0.321). These are correct and must be preserved.

---

## A3 — UK-7 red team: how to resolve the credit-framing over-promise

**Date:** 16 July 2026 · **Affects:** UK-7 · **Raised by:** all three G5 referees

**Consensus (binding, no adjudication needed).** Independently reached:

| Finding | Referees |
|---|---|
| Price-base contamination: AR7 quoted in 2024 base, AR1–AR6 in 2012 base; the "post-crisis re-rating" is partly an artefact (onshore flat, solar *below* AR6 in 2012 prices; only offshore's re-rating is real). AR3's 2012-real strikes are also compared against nominal market prices, overstating the merchant premium | R1, R2 |
| Title/abstract over-promise "credit risk" that §7 admits is not measured | R1, R3 |
| "AR4 first vintage below market" is false — AR1 (−£49.60) and AR2 (−£79.81) were negative in 2022 (supervisor verified against `realized_strike_vs_reference.csv`) | R1, R3 |
| Van Steenberghe & Ovaere (2025) — closest prior on the same terrain — under-engaged | R1, R3 |

**Disagreement to adjudicate.** How to cure the credit over-promise:

- **R1:** either reframe around revenue risk, *or* add a stylised DSCR-by-vintage sensitivity (R1's stated preference) to earn the credit claim.
- **R3:** retitle *and* quantify the AR3 deferral premium (computable from public data: output × (capture price − indexed strike)).

**Supervisor resolution: do the honest quantification AND retitle; treat the DSCR bridge as optional and clearly labelled.**

1. **Retitle** so the title states what the paper measures. Two referees asked for this
   independently, and §7 itself concedes no credit metrics are computed. A title that
   promises measurement the paper defers is the single highest desk-rejection risk
   (R3 estimates 40–50%).
2. **Quantify the AR3 deferral premium** — required. It is computed from data already
   held, converts "the option was valuable" into a number, and foregrounds what both
   R1 and R3 identify as the paper's most citable finding. This is real measurement,
   not framing.
3. **The stylised DSCR-by-vintage sensitivity is OPTIONAL.** It requires assumed capital
   structures, which are not measured. It may be included **only** as an explicitly
   labelled illustrative sensitivity in the appendix, with every assumption stated and
   sourced, and must never be presented as an estimate of realized credit outcomes.
   If it cannot be built on stated, defensible assumptions, omit it — the programme's
   no-fabrication rule outranks a referee's stylistic preference.

Rationale: R1 and R3 disagree on the *route*, not the *destination* — both require that
the paper either measure credit or stop claiming it. Route (2) satisfies both with real
data; route (3) satisfies R1 only, at the cost of introducing assumptions. Take the
measurement, keep the assumptions optional and quarantined.

**Reassurance on record.** R2 (reproduction referee) could not break a single number:
all of Tables 2/3/4 and A1–A5 and independent parquet recomputations matched exactly,
and §5 definitions match the code. The G1/G2 audit and reference-verification layers
held under expert attack. Every red-team finding is framing, sampling or institutional
interpretation — none is a computational error.

---

## A4 — UK-11 red team: what the paper is now entitled to claim

**Date:** 16 July 2026 · **Affects:** UK-11 · **Raised by:** all three G5 referees

**Unanimous consensus (binding).** Reached independently by three referees from three
disciplinary angles:

| Finding | Referees |
|---|---|
| **The corrected measurement mechanism invalidates the LA-level causal narrative.** The small-area model's predictors are static attributes retrofit cannot change, so an LA's own delivery has no direct pathway into that LA's published rate. §7.1 still tells a "dwellings cross Band C, households leave the count" story *at LA level*. The within-LA estimates may be regional improvement misallocated via static attributes. **Direct test: region × year FE.** | R1, R2, R3 |
| The possessions null is underpowered and cannot carry "hardship unchanged" | R1, R3 (R2 concurring in minors) |
| "Partly by definition" is asserted, never quantified | R1, R3 |

**Referee-only findings, also binding (R2, uncontested by the others):** CS assumes
unconditional parallel trends between groups the paper's own r = 0.70 targeting result
shows are incomparable (never-treated IMD 15.9 vs treated 22.2); the pre-trend Wald
draws **zero** placebos from cohort 2020, which supplies 43 of 87 treated LAs and all of
e = +4; and the p75 binarisation is consequential — ATT is −0.62 / −0.76 / −1.26 at
p70 / p75 / p80, i.e. the headline **doubles** across defensible thresholds.

**The decision this forces.** R1's calibration puts pure reclassification at ~1–3 pp per
100 measures/1,000 households, so the −1.76 pp headline sits *inside* the range that
definitional removal alone would predict. Combined with an uninformative hardship null,
the paper can no longer claim "the metric improves while hardship does not."

**Supervisor resolution: weaken both claims, and the thesis gets stronger.** The
defensible paper says:

1. **The metric moves**, and the effect is threshold-sensitive (report the p70/p75/p80
   range as a headline range, not a point estimate).
2. **The movement cannot be distinguished from pure reclassification.** Compute the
   definitional calibration; if −1.76 pp lies inside the reclassification band, say so
   explicitly. This is the strongest available form of the paper's own Goodhart thesis:
   not "partly definitional" but "indistinguishable from wholly definitional".
3. **Hardship is not shown to be unchanged; it is unmeasured at this resolution.**
   Replace "no response" with the MDE arithmetic: the design could not detect even
   complete elimination of possession risk among treated households. An underpowered
   null presented as evidence of absence is the error this programme exists to prevent.
4. **The LA-level causal narrative in §7.1 goes** unless region × year FE survives it.

The resulting claim — *Britain's principal retrofit subsidy moves the indicator it is
scored against by an amount indistinguishable from definitional reclassification, and
open data cannot tell you whether hardship changed* — is a sharper and more useful
policy finding than the one the paper currently makes, and it is defensible.

**Factual error to fix:** the title says "Britain"; the analysis is **England-only**
(296 English local authorities). ECO is a GB scheme; the estimates are not.

**Citation that looks wrong but is right:** R1 flagged reference [50] "21st Edition"
against DOI suffix `-22`. The UK-11 fix agent verified against DataCite that suffix and
edition are offset by one (`-22` = 21st Edition, 2026); `-23` does not exist. The
citation stands, but must carry a short note — a correct citation a referee reads as
wrong still costs credibility.

**Reassurance on record.** R2 re-ran `03_analysis.py` in an isolated copy and regenerated
`analysis_summary.json` **byte-identical** to the deposited one; every figure in Tables
2–6 and A1–A3 verified. As with UK-7, no computational error was found — the failures are
inferential and interpretive.

---

## A5 — UK-11: the headline finding did not survive. What the paper becomes.

**Date:** 16 July 2026 · **Affects:** UK-11 · **Trigger:** Rev 3 computations ordered by A4

**The test the referees demanded, run on the paper's own data:**

| Specification | b (pp per +100 measures/1,000 hh) | se | p |
|---|---|---|---|
| LA + year FE (the published headline) | −1.759 | 0.315 | <0.001 |
| + region × year FE | −0.920 | 0.223 | <0.001 |
| + IMD 2019 × year | +0.106 | 0.325 | 0.744 |
| + baseline fuel poverty × year | +0.585 | 0.269 | 0.031 |
| **Full battery** | **+0.175** | 0.174 | **0.314** |

The estimate halves under region × year and **dies under attribute × year**, retaining 10%
of baseline. Baseline-FP × year flips it positive and significant: the signature of
**convergence by baseline level, not local delivery**. The CS design agrees — residualising
on region × year cuts the ATT from −0.757 to −0.275.

**Three findings compound it:**
1. **Definitional band 0.87–3.88 pp contains −1.76 pp** (implied 0.176 exits/measure). The
   data cannot reject that the *entire* effect was reclassification.
2. **Possessions MDE 0.415/1,000** requires treated households' claims to fall **245% of
   baseline** — more than complete elimination. The null is uninformative, not evidence.
3. **TWFE weights are 72.4% on the 51 always-treated LAs the CS design excludes.** The two
   estimators never described the same population; the reported "corroboration" was not
   apples-to-apples.

**Supervisor resolution: the evaluation paper is dead; the measurement paper is real.**

UK-11 may no longer claim that ECO reduces official fuel poverty. It must not be quietly
softened into "suggestive evidence" — the full battery returns p = 0.314 with the sign
reversed. The paper is rewritten around what the data *does* support, which is a stronger
contribution for this journal than the evaluation ever was:

1. **Targeting is real and measurable** (r = 0.70; 3.5× quintile gradient). Descriptive,
   robust, unaffected.
2. **Naive evaluation of a targeted programme recovers targeting, not effect** — now
   demonstrated with a full battery, not asserted: −0.52 → −0.06 in the cross-section, and
   −1.76 → +0.175 in the panel.
3. **The official metric cannot distinguish reclassification from hardship relief** — with
   arithmetic: the effect lies inside the definitional band.
4. **Open data cannot detect hardship effects at this resolution** — with the MDE, not a
   shrug.
5. **Therefore the indicator is structurally incapable of validating the policy it scores.**
   That is the Goodhart thesis, now *demonstrated* rather than argued, and it generalises to
   every efficiency-conditioned energy-poverty metric.

This is a measurement-critique paper, not a programme evaluation. It is more honest, more
methodologically useful, and better suited to Ecological Economics than the original.

**Discipline to preserve.** The pipeline found two significant offsetting coefficients in
the decomposed landlord null (arrears −0.223, p = 0.017; s.21 accelerated +0.199,
p = 0.028), then applied the *same* battery that killed the headline and watched it collapse
to +0.076 (p = 0.566). It reported the result as fragile rather than as a finding, on the
grounds that a laxer standard there would reproduce exactly the asymmetry R3 criticised.
**Ratified.** No result in this paper may be held to a lower evidential bar than the one
that killed its headline.

**Pipeline corrections to referees (16 of 20 referee assertions verified; 4 corrected):**
measures-per-home 1.722, not R1's 1.4 (their dilution arithmetic was ~20% optimistic);
landlord baseline 2.92/1,000, not R1's 4–6 (this *strengthens* R1's own point — the required
fall rises to 245%); levy £57.23/household-year and £1.63bn/yr, not R1's £35–40 and £1bn
(~50% higher, direction right). R2's threshold figures reproduced exactly (−0.624/−0.757/
−1.257), as did R3's 0.18 exits-per-measure (0.176).

**Not computable, and stated as such:** the ECO-specific band-crossing share (Table 4.4
publishes matrices for LAD/HUG/SHDF only — no ECO matrix exists in any edition), so a
clearly-labelled grant-scheme analogue plus a sensitivity grid is used; levy incidence by
decile (needs LCFS/NEED), so regressivity is stated but unsigned.

---

## A6 — UK-11: a surviving result was buried. The symmetry rule cuts both ways.

**Date:** 16 July 2026 · **Affects:** UK-11 · **Raised independently by:** round-2 referees
R1 (ecological economist) and R3 (editor) · **Verified by the supervisor against
`data/processed/redteam_summary.json`**

**The finding.** §A5 ratified: *no result in this paper may be held to a lower evidential
bar than the one that killed its headline.* The paper broke that rule in the opposite
direction to the one anticipated — it held a result to a **higher** bar and buried it.

Under the **full battery** that reversed the fuel-poverty headline to +0.175 (p = 0.314):

| Possession margin | coef | p | Verdict |
|---|---|---|---|
| Landlord, arrears-only (`K6_landlord_arrears_only_full_battery`) | +0.076 | 0.566 | collapses |
| **Landlord, pooled** (`K6_landlord_all_full_battery`) | **+0.419** | **0.018** | **survives** |
| **Section 21 accelerated / no-fault** (`K6_landlord_accelerated_s21_full_battery`) | **+0.344** | **0.00074** | **survives strongly** |

The pipeline reported only the arrears collapse and applied "fragile" to the whole table.
Two margins clear the battery, both **positive**: more retrofit delivery is associated with
**more** landlord possession claims and **more** no-fault evictions. R1 reports s.21 is
significant in *every* specification.

**Supervisor resolution: report and interpret it; do not dismiss it, and do not oversell it.**

1. **"Fragile" applies to the arrears margin only.** The label must be corrected in Table A5
   and §6.5. Applying it to margins that survived is the same asymmetry the paper exists to
   criticise, and it is fatal to a paper whose entire authority is evidential hygiene.
2. **The result must be discussed in the main text**, not left in an appendix. It is the
   renoviction/displacement hypothesis — landlords upgrade, then evict — which is a live
   policy concern in precisely the MEES/EPC-mandate setting this paper addresses.
3. **It must receive the same scrutiny as the headline, not a free pass.** Specifically:
   the battery includes IMD × year and baseline-FP × year, but **tenure composition × year
   is not among the controls**. ECO targets areas with more private rental; private rental
   is where s.21 exists at all. Test it. If a private-rented-share × year control absorbs
   the coefficient, say so and the finding is a targeting artefact. If it survives, the
   paper has a second, independent, positive result — and must report it as such.
4. **R1's related correction stands:** the 245% dilution headline uses the all-household
   baseline, while the paper's own targeting result implies treated households have 2–4×
   the mean claim rate. At 3× the required fall is ~82%, so "more than eliminating every
   claim" is not strictly earned. Recompute and restate.

**Why this matters beyond UK-11.** The pipeline did exactly what it was told (§A5: apply the
same battery), reported the margin it had been asked about, and the summary flag it wrote
(`K_arrears_survives_full_battery = False`) was *true but partial*. The manuscript then
generalised one margin's collapse to the whole table. No one lied; a true statement about a
subset became a false statement about the set. **Lesson for the programme:** a boolean
summary flag must name its scope, and a "fragile"/"null" label must be applied per-margin,
never per-table.

**Resolution supplied by round-2 R2 (econometrician), adopted.** The surviving positives are
**infeasible as treatment effects**: the dilution feasibility ceiling is ~0.17 claims/1,000,
an order of magnitude below the +0.344 and +0.419 coefficients. A retrofit programme reaching
~7% of an area's stock cannot move an area-level claim rate by that much through any causal
channel. They are therefore evidence of **residual confounding**, not a suppressed finding —
most plausibly tenure composition (ECO targets private-rented stock; s.21 exists only there),
which the battery does not control. This is the principled interpretation A6 demanded and the
paper must give: report the coefficients, state the feasibility ceiling that rules them out as
effects, and test the tenure channel. Do not celebrate them; do not bury them.

### A6 CORRECTION (16 Jul 2026) — the supervisor's hypothesis was wrong

The tenure test was run. **s.21 survives it untouched: +0.3436 (p = 0.0007) → +0.3449
(p = 0.00018)** — the coefficient moves by 0.001 and becomes *more* significant. Adding social
rented share as well: +0.319. The feasibility ceiling verifies at **0.1696** (R2: ~0.17), so
landlord_all is 2.5×, s.21 **7.3×** and mortgage 1.7× above it.

**I posed a false binary.** A6 offered: absorbed by the tenure control = artefact; survives =
a second finding. The data give neither. The positives are **infeasible as treatment effects**
(7.3× the ceiling) **and the confounder I proposed is not the explanation** (the control does
nothing). The honest statement is narrower than either branch I allowed:

> Under the full battery, two possession margins carry positive coefficients that are
> infeasible as treatment effects at any plausible dilution, and the leading candidate
> confounder — tenure composition — is refuted by direct test. The residual is unexplained.
> It is reported, not resolved.

The pipeline is right and I was wrong; adopted as the paper's wording. The remaining candidate
(differential post-2022 eviction dynamics) cannot be tested in open data without household
linkage. **Do not** let "unexplained" drift into "no effect" or into a renoviction claim: the
paper states what it found and where the explanation ran out.

**Process note.** This is the second time a pipeline has corrected a supervisor ruling on
evidence (cf. the UK-8 Rev 2 figure I relayed and the pipeline refused). The rule stands: an
adjudication is a hypothesis until the data answers it, and agents must contradict it when it
does.

---

## A7 — UK-11 round 2: the null survives adversarial testing, on a repaired control set

**Date:** 16 July 2026 · **Affects:** UK-11 · **Source:** round-2 R2 (econometrician), verified

**The null is real.** R2 attacked the negative result with three independent tests and it held:

1. **Identifying variation survives.** The battery absorbs only **43.3%** of within-(LA, year)
   treatment variance; 56.7% remains, and the treatment SE **falls** (0.315 → 0.174) — the
   opposite of the signature a no-variation artefact would leave.
2. **Adversarial Monte Carlo on the real treatment paths.** A true homogeneous effect of −1.0
   survives the full battery at −0.99; a true effect *proportional to baseline fuel poverty*
   (the worst case for collinearity) survives at −1.32. **Only the zero-effect DGP reproduces
   the observed collapse.**
3. Independent re-estimation by different algorithms reproduced Table 4 exactly (5/5), the CS
   ATT to 4 dp, and regenerated both JSONs and all four figures byte-identically.

**But the tightest specification uses a contaminated control.** **55.3%** of the December-2025
ECO stock (2,012,689 of 3,641,293 measures) **predates the 2019 "baseline"**, and
corr(stock₂₀₁₈, fp₂₀₁₉) = 0.50. Baseline fuel poverty is therefore treatment-exposed, and the
claim that "+0.585 is the signature of convergence" **must be withdrawn**.

**Supervisor resolution:**

1. **The headline moves to the clean-controls specification** — region × year FE + IMD × year
   (pre-determined controls only): **b = +0.076, se = 0.191, p = 0.69, CI [−0.30, +0.45]**.
   The null stands without leaning on a treatment-exposed regressor. Report the
   57%-variance-retained diagnostic and the Monte Carlo alongside it: a null that survives
   adversarial testing is a *result*, and must be shown to be one rather than asserted.
2. **Withdraw the convergence claim.** Keep baseline-FP × year in the table as a *diagnostic*,
   explicitly flagged as treatment-exposed and therefore not interpretable as a control.
3. **Add the paper's strongest missing sentence (R2's M3).** The full-battery CI **excludes the
   entire 0.87–3.88 definitional band** (0 of 999 pairs-cluster bootstrap draws ≤ −0.87): the
   local rate registers **less than the minimum mechanical reclassification**, independently
   confirming the §5.1 transmission model. Note honestly that band *containment* is
   near-unfalsifiable as used (the floor is a grid choice) — the *exclusion* result is the
   falsifiable one, and it is the one the paper should lead with.
4. **Fix Table 6 (2 cells failed to reproduce).** The TWFE variance-share column used within-LA
   demeaning; correct two-way FWL partialling gives **72.0 / 9.0 / 19.0**, not 72.4 / 23.2 /
   4.4. The 72.4% headline and the qualitative claim survive; the companion cells do not.
5. **Fix the `hdfe()` degrees-of-freedom bug**: it assumes one connected FE component, but
   LA + region×year has 9. SEs are ~0.3% conservative — direction safe, but a hand-rolled
   estimator carrying the paper's central claim must be right.
6. **Re-base the 245% arithmetic** (R1 and R2 concur): it assumes treated households have the
   all-tenure population-average claim rate, contradicting the paper's own targeting result.
   At 3× the required fall is ~82%, so "more than eliminating every claim" is not earned.
   Add the dilution feasibility ceiling (~0.17 claims/1,000), which also disposes of A6's
   surviving positives.
7. **Soften "recovers targeting, not effect"** — quote the null with its CI in the abstract.

**Standing.** Two round-2 referees expect to accept a competent revision; the third
(editor) recommends moderate revision and no desk-reject. Across two rounds and six
referees, ~120 numbers were independently checked and **two failed to reproduce under their
stated definition** — both companion cells, neither changing a conclusion.

---

## A8 — UK-12: the novelty claim is false. NEED already does this.

**Date:** 16 July 2026 · **Affects:** UK-12 · **Raised by:** red-team R3 (editor) ·
**Verified independently by the supervisor against DESNZ documentation**

**The finding.** UK-12's Conclusion claims it combines "two open national datasets that had
never been combined." **This is false.** DESNZ's **National Energy Efficiency Data-Framework
(NEED)** has linked EPC records to meter-level gas and electricity consumption at property
level for the GB stock for years. DESNZ's own Annex A states NEED "matches meter level
electricity and gas consumption data to domestic properties in Great Britain", address-matched
and "linked on the UPRN", and NEED publishes consumption by EPC band. The manuscript never
cites NEED. It is a flagship product of the department whose data the paper uses, in the
paper's exact domain — a referee at Energy Economics finds this immediately.

R3 also identified two further prior works the paper must engage:
- **Few et al. (2023, *Energy and Buildings*)** — already did modelled-vs-metered for GB at
  certificate level.
- **Mathew/Wallace (LBL)** — actual energy use predicts *commercial* mortgage default, which
  falsifies the paper's universal "None tests…" sentence as worded.
- **Cocco, Mendes & Naaraayanan (2026 WP)** — green-mortgage benefits show no relation to
  credit risk; directly adjacent to the paper's contribution.

**Supervisor resolution: delete the claim, cite NEED, and restate what is actually first.**

The contribution survives, but only if stated precisely. What NEED does **not** publish, and
what this paper can legitimately claim:

1. **The cross-area orthogonality result (r = 0.019) is the genuinely novel finding.** That
   labels over-predict was known (prebound; Few et al.). That modelled and metered carry
   **zero rank information across areas** — at exactly the level where lending portfolios
   aggregate and where the EPC-C mandate binds — was not. Lead with it.
2. **The first label-versus-meter horse race on credit-distress outcomes.** Mathew/Wallace did
   commercial mortgages; the residential label-vs-meter comparison stands, once reworded.
3. **Full-census, fully-open reproducibility.** NEED's property-level microdata is
   access-controlled (ADR UK/ONS secure); its public outputs are aggregate or an anonymised
   sample. A fully open, full-census construction is a real methodological contribution — but
   it must be claimed as *openness and coverage*, never as *first linkage*.

**Required:** kill the "never been combined" sentence; cite NEED and reconcile r = 0.019
against NEED's published property-level band gradients (they are not in conflict: NEED reports
within-band property-level gradients, this paper reports cross-area rank information — say so);
engage Few et al., Mathew/Wallace and Cocco et al.; reword the "None tests…" sentence.

**Also required (R3, MAJOR 4):** the **"100% of local authorities below parity"** headline
likely fails under the paper's own Census-household denominator — R3 computes Brent at
0.955 × ~1.071 ≈ **1.02**, i.e. above parity. Recompute the below-parity share per-LA on that
basis. The current defence ("correspondingly rescaled line") is circular and must go.

**Note on the new data.** The property-level EPC register supplied 16 Jul 2026 (23.5M
certificates, `uprn`, `total_floor_area`, `tenure`) removes the product-of-means construction
this paper was built on, but it does **not** close the NEED gap: property-level *metering* is
not public, so the paper still cannot do at property level what NEED does. The honest position
is unchanged — open, full-census, cross-area rank information.

**Superseded by A9.** The cross-area rank result named above as the surviving contribution is
itself an artefact. See below.

---

## A14 — UK-5: the Flood Re 2009 cutoff is not resolvable in public data. Blocked by design.

**Date:** 17 July 2026 · **Affects:** UK-5 · **Source:** Stage-0 identification check ·
**Verdict:** NOT IDENTIFIED — documented infeasibility, stopped before analysis

Flood Re eligibility turns on build date before 1 January 2009. The pipeline enumerated the
full 23,568,263-certificate register (not a sample) and established that the cutoff cannot be
resolved in the public data:

1. **2009 is not a band edge.** `construction_age_band` puts the cutoff strictly *inside*
   "2007-2011" and "2007 onwards"; nearest edges are 2007 and 2012. 588,136 certificates
   (2.5%) sit in bands whose interval contains the cutoff, eligibility unobservable within.
2. **The exact-year subset is a publication-window artefact.** The register publishes
   lodgements from 2012 onward, so construction-time certificates for 2007-2011 cohorts are
   absent; distinct-UPRN counts step 5,558 (2008) → 6,601 (2009) → 63,702 (2011) → 162,045
   (2013) — an 11–29× rise impossible as a cohort density during the housebuilding bust,
   i.e. the lodgement window, not construction.
3. **Fuzzy/cohort designs at the nearest edges fail.** 2012 has both sides ineligible (no
   first stage); 2007 coincides with the Part L 2006 building-regulation uplift, conflating
   insurability with construction-standard vintage — the exact confound the 2009 design
   existed to avoid.
4. **No other public source:** PPD dates first sale not completion; VOA is LSOA-aggregate;
   address-level build dates exist only in non-public data.

**Supervisor resolution: blocked by design, like UK-1b — not withdrawn.** This is a *documented
data-infeasibility of a widely-proposed design*, which is itself a modest, honest, citable
finding. **Named unblock** (BLOCKERS.md): the 2008-2011 lodgement archive from the superseded
epc.opendatacommunities.org platform, via a user-level request to MHCLG; even then, EPCs became
mandatory for new dwellings only 6 April 2008, so at best a ~±8-month lodgement-date design in
Apr 2008–Sep 2009. **Process credit:** the pipeline ran Stage 0, returned NO, and stopped —
it did not force RDD estimates, flood-zone joins or EA downloads on an unidentified design.

---

## A13 — UK-1a: the finding is real, the mechanism is backwards. Major revision, likely retarget.

**Date:** 17 July 2026 · **Affects:** UK-1a · **Source:** all three G5 referees ·
**Verified by the supervisor against `analysis_sample.parquet`**

**The result survives, verified three ways.** All three referees reproduced the sign reversal
exactly; the measurement econometrician refit M1/M4 from microdata (match to 3 dp), confirmed
the inversion in raw unadjusted rates, and verified the concentration filter is the only M1/M4
difference. No manuscript table failed to reproduce.

**But the paper's mechanism is wrong, and I confirmed the correct one.** Event rate by
registered-office concentration is **non-monotone (inverted-U)**, computed from the estimation
sample:

| firms/address | 1 | 2–5 | 6–20 | 21–100 | **101–1000** | **1001+** |
|---|---|---|---|---|---|---|
| insolvency rate | 0.86% | 0.92% | 1.33% | 1.79% | **4.95%** | **0.25%** |

The inversion is driven by the **101–1000 band: insolvency practitioners**, whose offices
accumulate failed companies' registered addresses *upon liquidation*. This is **reverse
causality** — insolvency produces the concentration, not the reverse. The **1001+ mega-agents**
(the paper's own title, "75,522 companies at one address") have the **lowest** event rate and
barely enter the result; the title leads with the least relevant population. The paper's
"agent offices are well-rated A/B buildings full of shells" story is a **3.5pp** band tilt
(≤5-firm 20.0% A/B vs >5-firm 23.5%) — far too weak to reverse a sign, and R2's proposed
"energy-directionality" reframe rests on the same weak tilt. The removal of 3 IP addresses
flipping M4 band A from 2.62 to 0.54 (R1) is consistent with this.

**Unanimous secondary findings:**
- **No clustered SEs (all three).** The band is assigned at premises level; firms share
  addresses. Premises-clustered, M4 band A goes from p ≈ 1e-77 to **p = 0.08**. M1 (the
  filtered, recommended model) survives clustering. The headline p-value is an iid artefact.
- **Outcome-informative sample selection (R1, R3).** Listwise deletion on missing SIC drops
  201 of 1,332 primary events, 199 of them in liquidation — selection on the outcome, inside a
  paper about selection. Retain via an explicit missing category.
- **A concealment to fix (R1).** §5.1 presents band G's erratic path (0.81 → 3.35) as a cured
  non-convergence artefact, but the shipped *converged* run still shows band G 0.83 → 3.32
  (p = 6e-27), and Table 9 omits band G. Do not hide it; report it.
- Stale RESULTS.md §2.2 multiplicity figures (mean 8.31 vs shipped 10.25; max 30,610 vs 30,608).

**Supervisor resolution: major revision, and the mechanism correction makes the paper better.**

1. **Rewrite the mechanism around the inverted-U and IP-office reverse causality.** This is a
   *sharper* cautionary tale than the original: address concentration is partly an *outcome*
   (failed firms migrate to practitioners' offices), so an address join induces reverse
   causality, not merely selection. Show the event-rate-by-concentration curve as a headline
   exhibit. Drop the "well-rated A/B buildings" claim.
2. **Cluster everything at address level.** Report that M4's significance is an iid artefact and
   that M1 survives — this strengthens the paper's actual recommendation (use the filter).
3. **Fix the sample selection** (missing-SIC category) and **stop concealing band G**.
4. **Reconsider the title** — it leads with the mega-agent count, which the mechanism shows is
   the least relevant population.

**Venue (R2 and R3 concur; my mechanism finding tips it further):** Energy Economics is a likely
desk-reject as framed (~55–65%, R3) — the paper announces "this is not an energy result", the
energy outcomes are survivor-conditioned or not-identified, and the energy-directionality reframe
that would save EE-fit is weak. **Best expected value: Data & Policy** (methods/measurement), or
**Energy Policy** (where the EPC data-quality literature lives) if an energy venue is wanted.
Drop JBES (no econometric innovation in its sense). Novelty independently re-confirmed FIRST for
the sharpened claim (concentration-as-hazard + inversion + validated screen); the *fact* is not
novel (a Dec 2025 fincrime blog used nearly the same headline), which reinforces reconsidering
the title.

**Standing:** still the best-executed paper in the programme and its finding is real. The
revision is substantial (mechanism rewrite + clustering + selection fix) but every fix is
computable from data in hand, and none threatens the central result.

---

## A12 — UK-4: every event-study design fails its pre-trends. The causal paper is dead.

**Date:** 17 July 2026 · **Affects:** UK-4 · **Source:** red team (3 referees) + Rev 3 rebuild ·
**Verified by the supervisor against `es_triple_log_trans.csv`**

**The sequence.** UK-4 has now had three identification strategies, and all three fail the same
test:
- MEES 2018/2020 event studies: joint pre-trend F = 8.4 / 8.0 (established at G2, demoted to
  "descriptive").
- The naive 2026 announcement DiD: F = 5.84, p = 9.6e-15.
- The theoretically-motivated **triple-difference** (D-share × PRS-share × post) that R1 and R3
  demanded as the correct identification off the mandate's actual margin: **F(24) = 7.62,
  p = 4.7e-20**.

**Supervisor verification.** I read the triple-difference event-study coefficients directly.
The pre-period (2024–2025) carries individually significant, sign-switching interactions
(−0.033 in 2024-03, −0.025 in 2024-09, −0.024 in 2025-07, +0.023 in 2025-10) — no flat
counterfactual exists. The entire post-response is two months, **2026-04 (+0.032) and 2026-05
(+0.021)**, which are ~half-complete registration-lag data; every earlier post-month is null.
Drop the two provisional months and significance is gone (+0.0117, p = 0.065). Region×month FE
cuts the face-value estimate 38%. The +2.35% "effect" sits ~1.2–1.4× its own MDE — first-significant
at the detection boundary, high exaggeration risk.

**Earlier, the headline had already died** (verified by me and by R2): β_D −0.140 → −0.035
(p = 0.16) under a house-price control from the paper's own panel; −0.017 (p = 0.25) under full
controls. The "−12–18% less mortgage credit" was cheaper houses in the North.

**Two of the four original facts are someone else's** (R3): Buyuklieva et al. (2024, *Frontiers in
Sustainability*) and ONS's annual EPC statistics already publish the rural/deprivation geography.

**User decisions applied:** UK Finance data dropped entirely (reuse terms unconfirmable, series
discontinued 2021Q4, three referees said an unconfirmed-permission data statement is not
submittable); rebuild narrow and honest.

**Supervisor resolution: do not submit a causal claim. UK-4 is not a causal paper.**

What actually survives, and it is thin:
1. **A descriptive tenure-incidence fact** (computed independently by me and the pipeline from the
   23.6M-certificate register): owner-occupied stock is **more** D-or-below (65.3%) than
   private-rented (58.3%) than social (40.0%). The 2030 mandate binds PRS — the *better-rated*
   half of the low-efficiency stock — so it does not target the worst stock. Policy-relevant,
   needs no identification, but **partly replicates Buyuklieva et al. and ONS** — cite, do not
   lead. It also explains the dead triple-difference: cross-LA corr(D-share, PRS-share) = −0.18,
   so low-EPC and high-PRS geographies diverge and the interaction is thin by construction.
2. **A documented null** on why LA-level designs cannot yet identify the 2026 announcement effect,
   with the tenure-resolved property-level apparatus as the methodological contribution.

**Why not "defer and re-estimate like UK-1b":** the post-window recency (two incomplete months)
is real, but it is NOT the binding problem. The **pre-trend failure is structural** — the
high-D×high-PRS transactions series is not flat pre-announcement regardless of post-window
completeness. A complete 2026 PPD vintage fixes the power problem, not the parallel-trends problem.
So deferral does not rescue the causal claim; it would need a fundamentally different design
(a cleaner shock, an RDD on a threshold, or property-level panel data that is not public).

**Standing:** at most a short **Energy Policy** descriptive/measurement note (the tenure-incidence
fact + the honest null + the apparatus), or non-submission. This is the second paper to lose its
causal claim entirely (with UK-12), and unlike UK-2/UK-7/UK-8/UK-11 there is no strong residual
finding to rebuild around — the survivor is descriptive and partly pre-published. **Recommend the
note only if it is framed as a null-plus-apparatus contribution; otherwise stand it down.**

**Process credit.** The pipeline ran the triple-difference that its referees demanded — the design
most likely to *save* the paper — reported that it failed its own pre-trend test, and wrote "do
not submit a causal claim" into RESULTS.md. It also caught and corrected a wrong guessed DOI via
Crossref, and found the shared Census TS054 copy was an unreadable encrypted-at-rest artefact and
re-downloaded the public version. No number was adopted on trust; no result was salvaged.

---

## A11 — UK-8: the inversion is not robust. A3 was wrong. The paper is a protocol, not a result.

**Date:** 16 July 2026 · **Affects:** UK-8 · **Source:** all three G5 referees (JFS) ·
**Verdict:** unanimous **Major revision**, no desk-reject

**What survived, and it is a lot.** R2's verification is the most thorough in the programme:
- **Digitisation provably safe.** Minimum adjacent Late Action gap **2.01 pp**, so ranks are
  mathematically invariant to ±1.0 pp error, let alone the stated ±0.5. Monte Carlo (20k draws
  per width) returns ρ = −0.321 in **every** draw to U(±1.0); at ±2.0 pp the only alternative is
  −0.393, a *stronger* inversion. R2's own independent third digitisation (separate code, 6×
  render, 11 gridlines, calibration 12.8915 px/pp vs the audit's 12.894) matches the corrected
  pipeline to ≤0.20 pp and the audit to ≤0.01 pp. **The digitisation risk is closed.**
- **Sector mapping survives all 36 defensible alternatives** (Food C10/C10–11/C10–12; Crop
  ±A01.6/01.7; extraction B05–09/B05–08/B06+B09; other-manuf ±C33): official ρ ∈ [−0.43, −0.04],
  **positive in 0/36**; post-CIGA 0/36; broad 2/36 corners reach +0.036 at the least defensible
  mapping. Disclose that narrowing extraction to oil & gas moves ρ from −0.32 to −0.14.
- **0 of ~60 numbers failed to reproduce**, recomputed from the raw record-level CSV with
  independent code, including the exact reconciliation to published Tables 1b/1c.
- R1 independently ruled the digitisation acceptable for rank-only use.

**What does not survive: the headline.**

> **Under sector-specific linear or Poisson log-linear 2016–19 trends — the sector analogue of
> the paper's OWN fourth baseline — ρ flips to +0.14.**

Extraction was on a steep pre-2019 downtrend (54 → 26/yr), so its realised 124 is a **+243%**
excess; utilities were trending up (47 → 70). §5.1's claim that rankings are "insulated from
baseline choice" is **false at sector level**. R1 saw the same threat in the paper's own Figure 1:
rest-of-economy insolvencies climbed ~25% over 2016–19 while the CBES aggregate was flat, so the
flat-2019 baseline inflates measured excess exactly where the paper finds it — and the aggregate
excess already halves under a common trend (+33.4% → +12.7%).

**§A3 WAS WRONG, and I am the source.** I ratified "the inversion is robust in direction across
definitions; magnitude definition-dependent" and instructed the manuscript to lead with it. It is
robust only **within the baseline class the paper computes**. R1 made the deeper point I missed:
**the variants are near-duplicates, not replications** — running one test six ways is not
robustness. Both corrections stand against me.

**The n = 7 evidence, finally quantified** (R2 — the paper never did this):
- Exact null: **P(ρ ≤ −0.321) = 0.249**.
- Exact joint permutation test of "all six Late Action variants negative": **p = 0.157**.
- Power: the design **can** reject a strongly informative ranking (P(sample ρ > 0 | true ρs = 0.7)
  = 0.965) but **cannot distinguish uninformative from anti-informative**.

**Claim-accuracy errors, one against the paper's own table:**
- "never positive across all computed variants" is **contradicted by Table A3** (No Additional
  Action: +0.214 / +0.179 / +0.357).
- "−0.64 under a broader count definition" conflates definition with window (broad full-window is
  −0.536).
- "78,588 E&W insolvencies" is the 18-section filtered total; the all-section official total is
  **79,650**.
- **Chronology error in the central premise, three places** (R3): the crisis began Aug–Sep 2021,
  **~8 months before** the May 2022 publication — not after, as the abstract's "months later"
  says; §3.2 self-contradicts within one paragraph. Fixing it **strengthens** the paper:
  participants could see the shock and the ranking still failed to inform.

**Supervisor resolution: the paper is a validation protocol with a negative result, and must say so.**

1. **Delete the inversion claim.** The defensible statement is: *CBES's Late Action sectoral
   ranking was **not positively informative** about near-term small-company insolvency; all point
   estimates are negative, none significant (P(ρ ≤ −0.321) = 0.249; joint p = 0.157), and the sign
   is **not robust to sector-specific pre-trend counterfactuals** (+0.14).* Report the flip
   prominently — it is a limit on the claim, not a footnote.
2. **Lead with the protocol** (R1 and R3, independently). The durable contribution is the
   validation method plus the endogenous-policy blind spot (§7.2), not ρ. Retitle accordingly.
3. **Run the powered test that already exists** (R1). Count-based flagged-vs-rest: flagged ≈ +21%
   vs rest +34.8%, on **thousands** of insolvencies. It has actual power; it is the one
   statistically disciplined result available and it is currently left on the table.
4. **Report both leave-one-out results** (R1): ρ ≈ −0.60 excluding oil & gas (favourable) and
   ρ ≈ −0.26 excluding the 4-insolvency coke & petroleum cell (unfavourable). Neither is reported.
   Reporting only one direction would be the UK-12 error repeating.
5. **Qualify the priority claim** (R3, six independent sweeps + verification's four). "First
   backtest" **survives** but only as *"the first backtest of a supervisory climate stress test's
   **credit-loss projections** against realised outcomes"*. The abstract's "none of their
   projections has ever been confronted with realised outcomes" is refuted by the paper's **own
   ref [33]** (NGFS "Not too late" compared scenario price paths to realised prices).
6. **Cite Ramadiah–Fricke–Caccioli (2022, JEDC)** — flagged by reference verification, still
   uncited, now mandatory. And the **ONS release** "Rising business insolvencies amid high energy
   prices" (7 Oct 2022), which undercuts §2.4's "sectoral anatomy not systematically documented".
7. **Document the watchlist premise or reframe as hypothetical-use** (R1). The paper's licence
   rests on CBES-style rankings being consumed as near-term watchlists — asserted three times with
   **zero citations**. Pin 2–3 (BoE follow-up communications/SS3/19, bank Pillar 3/TCFD sector
   watchlists, rating-agency heat maps) or say plainly that the test is of a use not yet
   demonstrated.
8. **Two hardenings referees will otherwise extract painfully** (R3): insolvency **rates per active
   company** (excess counts conflate firm-population growth with distress — Education +83.9% is
   suspect), and an **exposure-weighted** rank variant (the inversion is driven by sectors that are
   1.1–1.3% of bank books).
9. **The honest floor belongs in the abstract** (R3): the compulsory-liquidation margin — closest
   to what CBES actually projects — is **ρ = −0.04 ≈ 0**. The text says so; the abstract must too.
10. **Ask the Bank for the Chart 4.4 data, or document that you did** (R1 and R3). The largest
    avoidable institutional-risk exposure.
11. Fix the Table 3 vs Table A1 reconciliation gap (74 expected / 125 actual insolvencies, R1).

**Standing:** no desk-reject from any referee; R3 would send it out on the strength of the data
integrity and the genuine novelty. The revision burden is entirely framing, scoping and two
unrun tests — no new data required.

---

## A10 — UK-2: the result holds, the defence does not, and the paper is undervaluing its own assets

**Date:** 16 July 2026 · **Affects:** UK-2 · **Source:** all three G5 referees (Energy Economics)
· **Verdict:** unanimous **Major revision**, no desk-reject

**The good news, established by simulation not assertion.** R2 simulated 2,000 datasets from a
gas-only DGP using the fitted M1 and the actual covariates/offsets: the observed M2
configuration (gas HR < 1 and squeeze HR > 1, both significant) occurred **0 times**; a
squeeze-only DGP reproduces it 54% of the time. The post-2022 quarters (high gas, positive
margin, 2 failures in 13 quarters) genuinely discriminate. **The joint model is identified; it
is not a definitional-identity artefact.** All three referees reproduced every number; nothing
failed.

**But three defences are wrong and must go.**

1. **The collinearity diagnostics are the wrong ones.** The paper quotes VIF 1.18–1.32 and
   corr 0.28 — *unweighted*. Weighted by the fitted Poisson μ, **corr(gas, squeeze) = 0.97**.
   That is effective near-collinearity, and it explains the instability: joint magnitudes range
   11.80 (signed) / 23.97 (clipped) / 6.48 (NB α=1) / 7.29 (NB α̂=0.49), while the simulation
   median under the squeeze DGP is **3.1** — so the quoted **11.8 is a noise-inflated tail
   draw**. The sentence "not a collinearity artifact" is an overclaim on a wrong statistic.
2. **"Mediation" is the wrong frame** (R1 and R2 concur). Squeeze ≡ allowance − (2.7·elec +
   11.5·gas): a mediator constructed from the exposure. The conditional gas HR is significantly
   *below* one — over-absorption, not absorption.
3. **The data reject the pure-margin restriction.** Reparameterising into cost and allowance
   rejects β_cost = −β_allowance at **p = 0.002–0.003** (allowance HR 0.06–0.07 vs cost HR
   3.19–3.67 per £500). "The squeeze" as a single sufficient construct is **not supported by
   the paper's own data**.

**Supervisor resolution: the rejection is a better finding than the construct it kills.**

The asymmetry is the result. |log(allowance HR)| ≈ 2.8 against |log(cost HR)| ≈ 1.16: the
**regulatory allowance is the dominant lever, not the market cost**. That is a sharper and more
policy-relevant claim than "a margin matters", and it is what the data actually say. Rebuild
§6–§7 around it.

### A10 CORRECTION (16 Jul 2026) — the supervisor's ruling was wrong; the cap attribution fails

Rev 3 ran the momentum horse race and **overturned the ruling above with its own evidence**.
Verified, 23 referee values AGREE / 0 disagree; the identification simulation independently
reproduced (gas-only DGP → observed configuration **0/2000**; squeeze-only → 53.2%).

| Test | Result |
|---|---|
| Momentum-only vs squeeze-only, AIC | momentum **wins in every convention**, incl. **cap-era-only** (70.4 vs 76.1 SOQ; 73.9 vs 82.9 EOQ) — not a pre-cap-sample artefact |
| μ-weighted corr(squeeze, momentum) | **0.944** — so the head-to-head coefficients are **not** quotable as a contrast (the pipeline applied R2's own standard to itself, unprompted) |
| With composition control | statistically **indistinguishable** (ΔAIC 0.6–2.0), both significant — R3's outcome (ii) |
| **Allowance's regulatory-specific residual** (49% of variance; R² = 0.513 on trailing cost) | **no hazard signal: HR 0.895 (0.512–1.565), p = 0.70** SOQ; 0.968, p = 0.93 EOQ |

**I was wrong.** The allowance dominates the margin decomposition **only through its correlation
with trailing cost** — i.e. as a *backward-looking price*, not as regulation. Its
regulatory-specific variation carries nothing. "The allowance is the dominant lever" does not
survive; neither does "the cap did it".

**The supported claim is broader and better:** **backward-priced revenue rigidity** kills unhedged
retailers. The cap is **one instance** of backward pricing, **not privileged** — fixed-tariff books
face the same dynamics with no cap, which is precisely what R1 and R3 warned the design could not
separate. It now transpires there is nothing to separate.

**Consequences, binding:**
1. **Retitle.** "How a Lagging Retail Price Cap Concentrated Supplier Insolvency" is not supported.
   The paper is about backward-priced revenue rigidity; the cap is the setting, not the cause.
2. **The margin mechanism stands** and is strong: M2a clipped **3.305** (2.222–4.916); **excluding
   the crisis window entirely 1.665, p = 0.00089**; HAC(4) *tightens* it (2.099–3.551).
3. **The composition/frailty finding is a headline result, not a robustness note.** Entrant-share
   control: ΔAIC **−14.7**; margin rises **2.73 → 5.69**; squeeze × frailty **1.651 (p = 0.00012)**;
   the entrant pool proxy is **exactly 0 by 2022Q1** — same squeeze, no susceptibles left. This
   resolves R1's 2022 counterexample *and* strengthens the mechanism.
4. **Early warning is dead outside the episode** (L1b 1.159, p = 0.421; L2b loses significance
   under HAC, p = 0.089). Report as within-episode only; the supervisory-indicator proposal goes.
5. **§3.4 corrected quarter-by-quarter**: both 2022 resets *did* raise the allowance (+£499,
   +£1,316) but **2022Q3 still sat at −£925** on the April allowance — R1 is right that the
   sentence is false *as an explanation*.
6. **The binding limitation, stated not attempted**: apportioning failures between capped SVT and
   unhedged fixed books needs per-supplier default-tariff shares, which Ofgem's portal aggregates
   away. Given the momentum result, the manuscript must **bound** the cap claim, not chase it.

**Process note.** This is the fourth supervisor ruling overturned by evidence (after the UK-8
"−0.79" figure, the A6 tenure hypothesis, and A3's robustness claim). The pipeline volunteered
the disconfirming test, applied a referee's methodological standard to its own preferred result,
and reported the outcome against the ruling it was given. That is the behaviour the protocol
exists to produce.

**Required (binding):**
1. **M2a is the headline gradient** (HR 2.73–3.03). Add the robustness the paper omits and R2
   supplied: it survives **excluding the crisis window entirely** at 1.66–1.68, p < 0.001. That
   is the paper's strongest result and it is currently unreported.
2. **M2 joint: direction only.** Reframe as a margin-sufficiency test. **Never quote 9.42–11.80
   as a gradient.** Report the reparameterised cost/allowance model and the rejected restriction
   as the finding.
3. **Fix the covariate misdescription** (R1 and R2 independently). §5.1 says "the negative part;
   0 pre-cap"; `03_analysis.py:94` uses the **signed** margin (−4.21 to +1.95; 22/40 quarters
   negative), with clipping applied only in the Cox panel. Either relabel or re-estimate clipped
   — R2 reports clipped gives 3.31–3.76, i.e. the result **survives and strengthens**. Report
   both.
4. **Inference.** HC0 on 40 serially dependent quarters is not credible (residual lag-1
   autocorrelation 0.18–0.37; bootstrap CI coverage 91%). Use HAC / block bootstrap.
5. **Re-scope the early-warning claim.** L1b **dies excluding the crisis window** (1.16,
   p = 0.42): the signal is **within-episode**. The §7.3 supervisory-indicator proposal is
   hindsight on n = 1 and duplicates stress-testing Ofgem has run since 2022 — demote from
   proposal to corroboration.
6. **Report the scan-corrected concentration p ≈ 2.6e-20** (R2). The post-hoc window objection
   is answerable; the test is not vacuous. Answer it rather than conceding it.
7. **Lead with SOQ.** The paper designates SOQ "safer" then leads with EOQ in Tables 2–3, and
   Figure 3's 2021Q4 point is ~70% inflated by the EOQ denominator.
8. **The 2022 counterexample the paper never discusses** (R1, from its own `census_quarterly.csv`):
   2021Q4 squeeze −£975 → **14 failures**; 2022Q1 −£976 → **2**; 2022Q3 −£925 → **1**. A 13×
   hazard gap at the same covariate value breaks the §5.1 homogeneous-hazard premise. Treat it as
   depletion of susceptibles / composition — and note §3.4's claim that the 2022 resets "raised
   the allowance substantially" is **false for Q3 2022**.
9. **Institutional gaps fatal at this journal** (R1): the **Energy Price Guarantee** (Oct 2022 –
   Jun 2023) is entirely absent — households never paid the £3,371/£4,059 cap levels the paper
   quotes, and §7.2's "transfers from households to incumbents" was substantially taxpayer-funded.
   Also missing: the April 2022 Market Stabilisation Charge; the first cap period was 3 months,
   not six; the 2017 PPM safeguard cap is ignored though its data is in the repo.
10. **The momentum horse race** (R1 and R3, independently). The squeeze is mechanically ≈ price
    momentum, and fixed-tariff books face the same dynamics with no cap. Run it against a
    trailing-average momentum covariate over the full 2016–2025 sample, or the cap attribution is
    not earned.

**Novelty — reposition, do not retreat (R3, verified independently).** The cap-squeeze mechanism
**is** the established consensus: NAO HC 68, Oxera-for-Ofgem, BEIS HC 236, PAC HC 41, Citizens
Advice *Market Meltdown*, and **Littlechild (2021, *Economic Affairs*) — peer-reviewed, and
uncited** (the paper cites only his 2019 JRE history). But R3 found **no peer-reviewed
quantification** of the allowance-shortfall→failure-hazard relationship. The honest claim is
**"the first peer-reviewed estimate of a consensus mechanism"**, with a subsection cataloguing what
each prior review concluded and stating the delta. Engage the rival explanation (lax licensing /
thin capital) as a hypothesis — the paper's own 2018–19 baseline of 15 failures under benign
prices supports the buffer channel.

**The census is the asset and is undersold** (R3, and my own earlier read). 56 events,
NAO-reconciled, correcting two errors in widely-cited secondary lists (Solarplicity's SoLR was EDF
not SSE; Toto failed 23 Oct not 18 Dec). **Deposit it with a DOI** and foreground it.

**Journal advice (R3):** Energy Policy is the better expected-value first target; Utilities Policy
the natural home. **Drop International Journal of Forecasting** from the ladder — two lagged
Poisson coefficients on one episode is not forecasting content.

**Also:** remove the spark-spread covariate's justification that it exists because of "the
project's original working title" — internal process language must never reach a referee.

---

## A9 — UK-12: the headline is a fuel-mix artefact. The paper does not survive.

**Date:** 16 July 2026 · **Affects:** UK-12 · **Raised by:** red-team R1 (energy economist),
**REJECT** · **Verified by the supervisor against the paper's own `la_panel.csv`**

**The finding.** UK-12's headline — modelled and metered consumption are essentially
uncorrelated across areas (r = 0.019), so EPC labels carry no rank information where portfolios
and mandates aggregate — is **an artefact of off-gas heating**. Off-gas homes (oil, LPG, solid
fuel) have no meter for their heating fuel, so the metered numerator measures the wrong
quantity exactly where model and meter must diverge for reasons unrelated to the label.

Reproduced independently from `data/processed/la_panel.csv` (2024, n = 318). Every figure R1
reported matches to three decimals:

| Statistic | R1 | Supervisor |
|---|---|---|
| r(modelled, metered), all LAs | 0.019 | **0.019** |
| corr(gas share, metered/hh) | 0.710 | **0.710** |
| r, gas share ≥ 0.70 | 0.388 | **0.388** (n = 284) |
| r, gas share ≥ 0.85 | 0.569 | **0.569** (n = 199) |
| r, gas share ≥ 0.90 | 0.616 | **0.616** (n = 125) |

Conditioning on gas share, R1 reports the label's coefficient on metered use at **+0.298
(SE 0.045, p = 2.4e-11)**. **The label does track metered consumption.** The paper's central
claim is not merely unsupported; it is inverted.

**The paper ran the check that would have caught this.** The on-gas restriction exists in
Table A4 — and the manuscript reports the *median gap ratio* from it, never the *correlation*,
which is the one statistic that restriction was needed for. Nobody hid anything; the wrong
statistic was carried forward from the right robustness check. Separately, the authors' own
`share_EFG_recent` correlates with metered use at **r = −0.436** — an alternative label measure,
already in their panel, that refutes their abstract.

**Two further MAJORs, both fatal to what remained:**
- **Figure 2 contains no label information.** The LSOA gap ratio divides LSOA metered use by
  its *LA's* modelled figure — a within-LA constant — so the decile gradient is arithmetically
  the metered gradient rescaled (0.602→0.830 = ×1.379; metered 11,540→17,081 = ×1.480). It
  cannot distinguish prebound from "deprived neighbourhoods have smaller dwellings." §4.4
  concedes this; the abstract, Highlight 3, §5.3 and §8 then call it "the prebound pattern at
  national scale." The only specification that *can* see label variation (between-LA, +0.0260,
  p = 0.0017) points the other way.
- **The distress contrast dies under region FE.** Label on mortgage claims −0.053 (p = 7e-04)
  → **−0.007 (p = 0.63)**; repossessions −0.323 → **−0.084 (p = 0.22)**; landlord claims
  −1.171 → −0.319. The meter survives but attenuates by more than half (+0.133 → +0.060).
  The paper's only novel limb is its least robust — and a region dummy is not an exotic test.

**Unresolved and prior to everything:** the paper never settles **primary vs delivered energy**,
despite citing Few et al. five times, whose title is "…metered *primary* energy use intensity."
If `energy_consumption_current` is primary, the modelled side is inflated *and*
fuel-mix-correlated — contaminating the correlation, not just the level.

**Supervisor resolution: the manuscript is withdrawn, not revised.**

Taken with §A8 (NEED already did the linkage; "never been combined" is false), nothing the
paper leads with survives: the linkage is not first, the orthogonality is an artefact, the
gradient is arithmetic, and the distress contrast is a region effect. There is no honest
revision of this manuscript — each repair points away from the design rather than within it.
R1's own read: the manuscript is **superseded** by the property-level paper.

**What replaces it (a new paper, not Rev 4).** The property-level register (23.5M certificates
with `uprn`, `total_floor_area`, `tenure`, `mains_gas_flag`) supports a genuine advance over
Few et al. Two design decisions must be settled **before** any computation, not bolted on:
1. **Primary vs delivered.** Settle from the SAP documentation first; it determines what is
   computed.
2. **Off-gas treatment.** Decide up front. Property-level data does not give an off-gas home a
   gas meter — this defect is on the metered side and is **not fixable with the new register**.
   The honest design either restricts to on-gas properties or models the fuel-mix explicitly.

**Fixable with the new data** (per R1, marked at my request): the LSOA-level modelled
denominator (highest value — kills the Figure 2 problem); the Jensen term (E[I·A] becomes one
line — delete §4.1's defence and Table A2 rows b/b′); the Census-share tenure proxy;
meters-per-household denominators. **Not fixable:** the off-gas defect, the primary/delivered
question, the transaction-selection of the certificate flow, and the region confound (which was
only ever a dummy the authors should have run).

**Independently confirmed by R2 (econometrician), who found a second artefact beneath it.**
R2 reached the off-gas finding separately (r 0.019 → 0.388 → 0.569 on the same restrictions)
and added a **Simpson's paradox**. Supervisor-verified from `la_panel.csv` (2024):

| Subsample | r | n |
|---|---|---|
| **Pooled — the paper's headline** | **+0.019** | 318 |
| England | +0.157 | 296 |
| **Wales** | **−0.826** | **22** |

Twenty-two Welsh local authorities, with a strong *negative* correlation, drag the pooled
statistic to zero. Wales is heavily off-gas: this is the same defect surfacing twice.

**R2's decisive argument against the range-restriction defence**, verified: restricting to
gas ≥ 0.85 *lowers* both standard deviations (modelled 2982.3 → 2046.5; metered 1893.9 →
1410.2) yet *raises* r from 0.019 to 0.569. Range restriction attenuates a correlation; here
it rises. Off-gas metering attenuation is doing the work, not label uninformativeness.

**Five numbers failed to reproduce (R2), including a sign error:**

| Claim | Manuscript | Recomputed |
|---|---|---|
| Between-cell Jensen bias, national | +0.02% | **−0.058%** — *sign wrong, and backwards vs the paper's own argument* |
| Between-cell bias, LA range | −0.45% to +0.65% | −0.829% to +1.027% |
| Like-for-like SAP ratio 2024 | 0.519 | **0.501** (ECUK share divided by `Total-domestic`, which carries oil/solid/heat/bio with zero appliances+cooking, while the numerator is gas+elec only; correct share 23.25%, not 20.43%) |
| sd(I) ≈ 80, sd(A) ≈ 45 (drives Table A2) | asserted | never computed; cell-mean sds are 32.3 / 11.0 |
| §3.4 gas coverage | 96.3% | 97.2% (96.3% is pre-drop, includes Scotland) |

**The Data-availability statement is false.** It asserts "every number … reproduced by running
the four scripts"; no script computes the Jensen quantities or Table A2 rows (b)/(b′)/stacked.
This must never recur: a reproducibility claim is itself a claim, and is checked.

**The novel mortgage result is stated against its own Table 4.** In the per-mortgaged-household
specification — the denominator that matches the claim — metered is +0.150 (p = 0.051) while
the **label** is −0.268 (p = 3.9e-04): larger and significant. The paper says "the meter
dominates outright." The rescue specification adds a mortgaged-share control to a rate that
already carries that count in its denominator; metered triples (+0.150 → +0.453) and the
control flips sign. R2 credits the authors for reporting p = 0.051 honestly in both table and
text: *"the numbers are clean, the prose isn't calibrated to them."*

**Lesson for the programme, and it is the sharpest one yet.** UK-12's construction work
(§4.1 scope wedge, §4.2, §4.3 denominators, Table A2 bounding) is competent, and the audit and
I both scrutinised it hard. R1's verdict: *"The authors armoured the part that was not under
threat."* The construction was defended at length; the **headline statistic was never
stress-tested against the obvious confound**, and the check that would have caught it was run
and its output misread. Rigour applied to the wrong target is not rigour. **Every paper must
identify the single statistic that carries its abstract, and attack that first** — before any
construction defence, robustness appendix, or bounding exercise. Add to the protocol: the G2
audit must name the abstract-carrying statistic and test it against the two most obvious
confounds in its own data, and any subgroup/restriction check must report the statistic the
restriction exists to inform, not a neighbouring one.
