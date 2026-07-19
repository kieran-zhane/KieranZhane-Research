# Integrative thesis: measuring the energy transition's imprint on credit risk with public data

## 1. The unifying research question

The energy transition is a repricing event that runs through the whole capital
structure of the economy. It changes the revenue of the assets that decarbonise
the electricity system, the solvency of the intermediaries that sell energy to
households, the supervisory scenarios that anticipate future losses, and the
public statistics that decide who is counted as poor and who is helped. Each of
these is, at bottom, a question about credit: whether a project's cash flows
cover its debt, whether a supplier's margin covers its purchases, whether a
bank's impairment projection was informative, whether a subsidy relieves the
hardship it is scored against. The programme this thesis integrates asks one
question in five settings: how does the energy transition reshape credit risk,
and what data-science methods are needed to measure that reshaping honestly when
the only admissible evidence is public administrative data?

The second clause is not a constraint bolted onto the first; it is half the
contribution. Public administrative registers are large, current, and free, and
they are increasingly the substrate of empirical finance and of official
statistics. They are also built for administration rather than for inference.
They record legal entities rather than economic ones, they publish survivors and
omit the dead, they carry attributes whose meaning shifts across an address or a
fuel type or a lodgement year, and they are saturated by the very policy
responses whose effects one wants to isolate. A programme that insists on public
data alone is therefore forced to confront, rather than assume away, the gap
between what a register says and what a researcher wants to know. The five
surviving UK papers are the results that survived that confrontation. Alongside
them the programme carries a methods trio built on a second public source, the
full Freddie Mac Single-Family Loan-Level Dataset, 48.6 million loans originated
across 107 quarters from 1999 to 2025 and sorted into six vintage regimes whose
full-population default rates move roughly fourfold across the macroeconomic
cycle: 10.55 per cent in the global-financial-crisis vintages against about 2.6
per cent in the calm eras, with the 0.98 per cent COVID reading a forbearance
measurement confound rather than genuinely low risk. The trio extends the
programme's question, how a macroeconomic regime reshapes credit risk and what
data-science methods are needed to measure that reshaping honestly on public
data, from the United Kingdom's administrative registers to the canonical public
GSE mortgage panel across three real macro regimes, and it is the strongest-
grounded work in the programme because it rests on twenty-five years of real
administrative data at national scale. The papers that did not survive that
confrontation, and the reasons they did not, are part of the argument.

## 2. Three pillars, one question

The programme organises its contribution under three pillars: P1, the climate
and transition drivers of credit risk; P2, quantitative and machine-learning
methods for credit risk under regime change; and P3, the distributional and
policy dimensions of the transition, principally energy poverty and fairness.
The five papers do not sit one to a pillar. They braid the three, because the
honest version of each result turned out to be a measurement claim with a policy
consequence, reached through a method that had to be hardened against a specific
data pathology. The mapping below names each paper's primary pillar and its
cross-pillar reach; Sections 3 to 5 develop the five UK survivors, and Section
4.3 develops the methods trio that gives Pillar 2 an empirical spine on real
large-scale GSE data.

Two papers are primarily P1. "When the Wind Pays Back" (UK-7) measures how the
transition reshapes the revenue, and therefore the project-finance credit
profile, of Great Britain's Contracts for Difference (CfD) fleet. "Backward-
Priced Revenue Rigidity and Energy-Supplier Failure" (UK-2) measures how the
2021 to 2022 energy-price regime shift transmitted into the solvency of retail
suppliers. Two papers are primarily P2. "Backtesting a Supervisory Climate
Stress Test" (UK-8) asks whether the supervisory apparatus built to anticipate
transition losses carried information about a realised transition-like shock.
"The registered-office artefact" (UK-1a) is the measurement paper on which the
others rest: it is about what happens to an estimate when a firm register is
joined to premises data through the address. One paper is primarily P3.
"Retrofitting the Metric" (UK-11) measures whether England's principal retrofit
subsidy moves the fuel-poverty indicator it is scored against, and whether that
movement can be distinguished from the indicator's own construction. Pillar 2
additionally carries a dedicated methods trio, three submission-ready papers on
the Freddie Mac loan-level panel. Before the trio, the methodological pillar
rested on UK-8 and UK-1a alone; the trio populates it with real large-scale
evidence independent of the UK registers, and Section 4.3 develops it.

## 3. Pillar 1: the transition as a driver of credit risk

### 3.1 UK-7: revenue risk in the assets of the transition

Renewable generation is financed disproportionately through non-recourse project
finance, so the special-purpose vehicle, not a corporate balance sheet, is the
credit-bearing entity, and its credit quality is governed by the revenue its
contract delivers across a price cycle. UK-7 builds the first realised, national-
scale record of how a two-way CfD behaves across such a cycle, from the
settlement record of the Low Carbon Contracts Company. Its findings are contract
facts, not model outputs. An entire auction vintage declined its contract: none
of the 22 Allocation Round 3 awards had activated, and the plants behind them
earned a measured merchant premium of 40.5 million pounds (bounded to 40.5 to
66.4 million) while their contracts lay dormant, an option exercised in the open.
One legal template spanned opposite instruments, with 2025 realised strike-minus-
capture gaps running from positive 130.55 to negative 2.95 pounds per megawatt
hour. The negative-price carve-outs arrived: the six-hour rule never triggered
while the 2017 to 2019 vintages were being financed, then cost 111 hours in 2025.
Capture ratios for CfD wind fell from about 1.00 to 1.02 in 2017 and 2018 to 0.88
to 0.92 in 2024 to 2026, and the decline runs through the measured output-price
covariance rather than the price level.

The discipline that makes UK-7 a credible contribution is what it declines to
claim. Its earlier framing promised credit risk that Section 7 admitted it did
not compute, and all three red-team referees converged on the over-promise. The
supervisor's ruling (ADJUDICATIONS A3) required the paper to retitle around what
it measures, to quantify the AR3 deferral premium from data already held rather
than gesture at it, and to treat any debt-service-cover sensitivity as an
explicitly labelled, assumption-laden illustration that must never be presented
as a realized credit outcome. The paper now maps its measured revenue facts onto
project-finance mechanisms and stops there. This is the transition reshaping
credit risk observed at the point where it is actually measurable, the cash flow,
with the credit inference left as scoped further work. Every table survived
independent recomputation by the reproduction referee without a single number
breaking.

### 3.2 UK-2: intermediaries under a price regime shift

UK-2 moves from the asset to the intermediary. It assembles and verifies a census
of 56 Great Britain energy-supplier failure events over 2016 to 2025, reconciled
exactly to National Audit Office counts and correcting two errors that propagate
through widely cited secondary lists. Failure was extraordinarily concentrated:
the seven months from August 2021 to February 2022 hold 51 per cent of domestic
failures against 5.57 per cent of supplier-months at risk, a rate 17.6 times
higher than the rest of the decade. In population Poisson hazard models the
failure hazard tracks the margin between the regulated price-cap allowance and
contemporaneous wholesale cost, not the price level, at a hazard ratio of 2.73
per 500 pounds per year of margin decrease, and, decisively, that gradient
survives excluding the entire crisis window at 1.66 to 1.68 with p below 0.001.

UK-2 is where the programme's method-under-regime-change concern (P2) is most
visible inside a P1 paper, and it is where the adjudication record is most
instructive. The red team demanded a horse race between the cap-squeeze story and
a cap-free price-momentum benchmark. The supervisor's first ruling (A10) held
that the regulatory allowance was the dominant lever. The pipeline then ran the
test and overturned the ruling with its own evidence: momentum fits at least as
well in every specification, including within the cap era alone, and the
allowance's regulatory-specific residual carries no hazard signal at all (hazard
ratio 0.90, p = 0.70). The recorded correction to A10 states the sharper and more
defensible claim that resulted: the mechanism is backward-priced revenue
rigidity, of which the statutory cap is one instance and not the privileged
cause, so a fixed-tariff book with no cap faces the same dynamics. The paper was
retitled accordingly. A homogeneous-hazard premise that the paper's own data
violate (14, 2 and 1 failures at essentially the same margin depth) is resolved
by composition: the margin bites hardest when the pool of thinly capitalised
entrants is large, and that pool was empty by 2022 Q1. The claim that finally
ships, a first peer-reviewed estimate of a consensus mechanism, corrected in its
attribution, is narrower than the paper began with and is the one the evidence
supports.

## 4. Pillar 2: measurement and inference under regime change

### 4.1 UK-8: can supervision anticipate transition credit losses?

UK-8 turns the question on the supervisory apparatus itself. The Bank of England's
2021 Climate Biennial Exploratory Scenario (CBES) published projected 30-year
credit-impairment changes for seven climate-vulnerable sectors, and no such
projection had ever been confronted with a realised credit outcome. The 2021 to
2024 energy crisis supplied one: a sudden, large, persistent repricing of fossil
energy inputs with disorderly-transition features. Using record-level Insolvency
Service data reconciled to the last digit against published official statistics,
the paper tests whether the CBES Late Action sectoral ranking was informative
about near-term insolvency. The answer is a disciplined negative: every point
estimate is negative but none is significant (Spearman rho = negative 0.32, n = 7,
exact null P = 0.249), and the sign is not robust, reversing to positive 0.14
under sector-specific pre-trend counterfactuals and to positive 0.04 on
insolvency rates per active company. The aggregate excess was large, positive
33.4 per cent, but it fell on low-energy-intensity consumer services rather than
the flagged energy-intensive industries, because targeted fiscal support shielded
exactly the sectors the scenario flagged. This is the paper's structural
contribution, the endogenous-policy blind spot: any scenario that omits the
fiscal reaction function will systematically misorder net-of-policy outcomes.

The adjudication for UK-8 (A11) is the clearest case in the programme of evidence
overturning the supervisor. An earlier ruling had ratified that the rank inversion
was robust in direction and instructed the manuscript to lead with it. The red
team showed, and the supervisor's own correction concedes in the first person,
that the inversion is robust only within the near-duplicate class of baselines the
paper first computed, and that running one test six ways is not replication. The
paper is now what the evidence supports: a reusable validation protocol carrying a
quantified negative result, with the honest floor stated in the abstract (the
compulsory-liquidation margin, closest to what CBES actually projects, is rho
approximately negative 0.04). The digitisation apparatus that renders the Bank's
chart into machine-readable form was itself stress-tested to exhaustion, the
minimum adjacent rank gap of 2.01 percentage points makes the ordering invariant
to the stated error, so the negative result cannot be dismissed as a measurement
artefact.

### 4.2 UK-1a: the measurement substrate

UK-1a is the methods paper on which the empirical logic of the whole programme
depends, because almost every question in P1 and P3 requires joining a firm
register to place-based administrative data through the postal address, and this
paper measures what that join does. Joining 1.3 million non-domestic Energy
Performance Certificates to the 5.7 million-company Companies House register and
regressing insolvency on premises efficiency inverts the expected gradient: firms
at the most efficient premises appear more likely to be in an insolvency process.
The cause is the registered office, which need not be the trading address. 60.5
per cent of companies share their registered address with at least one other, and
one address hosts 75,522. The sharpened mechanism, established after the red team,
is not concentration alone but reverse causality: the insolvency-rate curve by
address concentration is a non-monotone inverted U (0.86, 0.92, 1.33, 1.79, 4.95,
0.25 per cent across the concentration bands), and the inversion is driven by
insolvency practitioners' mid-sized offices, to which a failed company's
registered office migrates on the appointment of an office-holder. The address is
insolvent by construction of the field; the outcome moved the regressor.

The adjudication (A13) confirmed the finding three ways and corrected the
mechanism, which the paper had originally told backwards, and it forced a second
lesson that generalises: the naive model's headline significance was an artefact
of treating firms that share one premises as independent observations. Under
address clustering the naive coefficient collapses (band A p from about 1e-77 to
0.08) while the filtered model survives (band F odds 2.03 times band C,
premises-clustered interval 1.38 to 3.00). The paper deliberately presents the
surviving gradient as an association among survivors and not as a hazard, because
the register publishes no dissolved companies, so the survival design a
researcher would want is not identified with data that exists today. Stating what
cannot be identified, and why, is part of the contribution, and it is the same
structural humility that governs the sibling paper UK-1b, which was blocked by
design for the same missing-dissolutions reason.

### 4.3 The methods trio: reliability of default prediction under regime change

The two papers above populate Pillar 2 from inside the UK register work; a trio
of methods papers gives the pillar an independent empirical spine on the
canonical public GSE panel. All three are built on the full Freddie Mac Single-
Family Loan-Level Dataset, 48.6 million loans across 107 origination quarters
from 1999 to 2025, partitioned into six vintage regimes (pre-GFC, GFC, post-GFC
calm, COVID forbearance, rate-shock, and post-rate-shock). The regime signal is
large and real: full-population default rates run at 10.55 per cent in the
global-financial-crisis vintages against about 2.6 per cent in the calm eras, a
roughly fourfold macro shift, while the 0.98 per cent COVID reading is a CARES-
Act forbearance measurement confound rather than genuinely low risk. The trio is
the strongest-grounded work in the programme because it rests on twenty-five
years of real administrative data at national scale, and it carries the
programme's discipline unchanged: each paper was reviewed by three referees and
revised, and in one instance the paper's own central mechanism claim was
overturned by a referee-demanded experiment.

UK-M1 ("Marginal Coverage Is Not Reliability: Class-Conditional Conformal
Default Prediction Across Macroeconomic Regimes", target EJOR) is the trio's
sharpest measurement result and its clearest instance of the same evidence-
overturns-the-ruling discipline the UK survivors show. Split-conformal
probability-of-default sets calibrated on a calm pre-crisis era keep their
marginal coverage, and even over-cover, across the 2008, post-crisis, COVID and
2022 regimes, rising from 0.90 to as high as 0.99; but this is an artefact of a 1
to 7 per cent base rate, because a set attains coverage by predicting non-default
while its coverage of the default class, the decision-relevant object, is
essentially zero. Under a per-class threshold, default-class coverage holds at
nominal in the calibration era and collapses across every regime boundary in both
macro directions, by 14 to 45 points (multi-seed default-class coverage at the
0.90 target: pre-crisis 0.911, GFC 0.745, post-GFC 0.533, COVID 0.440, rate-shock
0.600; the finer orderings between crises fall within overlapping confidence
intervals and are not claimed). The paper's earlier draft attributed the collapse
to concept shift, on the ground that weighted conformal did not repair marginal
coverage; a red-team referee showed that this tested the wrong object, and the
demanded experiment overturned the mechanism claim, running weighted conformal on
the defaulter class recovers default-class coverage (GFC 0.769 to 0.921),
matching in-regime recalibration (0.904), so the failure is a covariate shift in
the defaulters' own feature distribution, crisis defaulters being prime-looking
loans unlike their pre-crisis counterparts. The correction is on the record, and
the paper is honest that this diagnostic fits its domain classifier on a crisis-
era defaulter slice and so uses the same in-regime information as recalibration:
it identifies the mechanism rather than supplying a label-free repair. The
transferable methods finding, that on imbalanced credit data a marginal
reliability metric is satisfied by the easy majority class and conceals near-
total failure on the minority default class, so reliability must be measured
class-conditionally, generalises well beyond this dataset; in-regime
recalibration on about 2,000 loans (roughly 140 realised defaults) restores
coverage, and group-conditional (Mondrian) calibration equalises default-class
coverage across credit-score bands (spread 0.617 to 0.064). A conformalised
lifetime-PD survival band inherits the same imbalance pathology and is reported as
a limitation rather than a contribution.

UK-M2 ("CreditShift: A Released Multi-Crisis Benchmark for Default-Prediction
Robustness Under Regime Change", target International Journal of Forecasting)
turns the UK-M1 finding into shared infrastructure. It is the first released,
versioned, multi-crisis regime out-of-distribution benchmark for credit default,
a gap the field has left open because credit has no WILDS or TableShift analogue
and TableShift's single credit task is a non-temporal split. Because the SFLLD
licence forbids redistributing rows, the benchmark ships as a licence-compliant
build recipe, a deterministic split rule with a baseline zoo and a decay suite,
that reproduces byte-identically from a licensed download. Across all five
baselines (logistic regression, gradient boosting, MLP, XGBoost and LightGBM)
class-conditional default-class coverage decays across every regime boundary
while marginal coverage rises, often where AUC barely moves; and calibration
decay and coverage decay are distinct failures needing distinct repairs, because
recalibration fixes the expected calibration error but, under a stale conformal
threshold, wrecks the prediction sets, a conformal re-fit fixes coverage but not
calibration, and only doing both fixes both. A robustness-aware leaderboard
places the three boosted trees in one cluster ahead of logistic regression and
the MLP, though no model is robust in absolute terms. The paper is honest that
its novelty is narrowing rather than wide, a 2026 temporal-evaluation framework
and TableShift being near neighbours; the daylight it claims is the released
multi-crisis artefact itself.

UK-M3 ("Explanations a Supervisor Can Test: A Regulator-Aligned Evaluation
Battery for ML Credit Models", target EJOR) carries the trio into the
supervisory-explainability question. It specifies a pre-registered XAI evaluation
battery, cross-method disagreement, stability, monotonicity, recourse validity
and robustness, mapped to verbatim, page-anchored clauses of the EBA report
EBA/REP/2023/28 and the ECB Guide to Internal Models of July 2025. The wedge is
computed on a real pre-GFC to GFC regime retrain rather than a within-dataset
stub: adverse-action recourse computed under the pre-GFC model survives a within-
regime bootstrap retrain 83 to 94 per cent of the time but a real GFC regime
retrain only 51 to 66 per cent (scorecard 0.943 to 0.514), the effect persists
under a threshold-neutralised variant matched on reject rate, explanation
stability drops, and the top adverse-action driver flips from credit score to
interest rate. The paper is honest about where the signal is clean and where it
is not: the per-instance recourse-invalidation signal sits about 18 sigma above
the bootstrap baseline for the linear scorecard but is noise-dominated at roughly
2 to 6 sigma for the gradient-boosting and MLP models, and it reports this rather
than smoothing it; and because the SFLLD carries no protected attributes, its
adverse-action reasons are observable features only. Positioning is again
narrowing (Ye and Chen 2025, Shivogo John 2025); the contribution is the specific
combination mapped to EU supervisory text, with recourse robustness under
retraining as its least-covered axis.

## 5. Pillar 3: distribution, policy, and the reflexivity of indicators

UK-11 carries the distributional pillar and is the programme's sharpest example
of a policy conclusion reached through a measurement argument. England's official
fuel-poverty indicator, Low Income Low Energy Efficiency, counts a household as
fuel-poor only if its dwelling sits below Band C, and the Energy Company
Obligation (ECO) is the subsidy that raises that band. When the instrument acts
on a constitutive term of the measure that scores it, the subsidy improves the
indicator partly by construction, and whether it relieves the underlying
deprivation becomes a question the indicator cannot answer. The paper names this
configuration metric-embedded treatment and quantifies it on an open panel of 296
English local authorities linking 3.64 million ECO measures to official fuel
poverty and possession claims. Delivery is strongly targeted (r = 0.70 with
deprivation). A within-authority estimate of negative 1.76 percentage points per
100 measures per 1,000 households halves under region-by-year fixed effects and,
on controls fixed before delivery began, becomes a precise null (positive 0.08,
p = 0.69, 95 per cent interval negative 0.30 to positive 0.45). Crucially, that
null's interval excludes the entire band that pure definitional reclassification
alone would produce (0.87 to 3.88 percentage points, 0 of 999 bootstrap draws):
the published local rate registers less movement than local reclassification
would require, and the hardship question cannot be adjudicated at this resolution
because detection would need treated households' claims to fall by 49 to 245 per
cent of plausible baselines.

No paper in the programme has a denser adjudication trail, and none illustrates
the value of adversarial review better. The first red team (A4) invalidated the
local-level causal narrative and forced the region-by-year test. Running that test
(A5) killed the headline evaluation claim outright, and the supervisor ruled the
evaluation paper dead and the measurement paper real: ECO may no longer be said to
reduce official fuel poverty, and the paper is rebuilt around the demonstrated
Goodhart result, that a naive evaluation of a targeted programme recovers
targeting rather than effect, and that the indicator is structurally incapable of
validating the policy it scores. Two further rulings show the discipline cutting
both ways. A6 caught the pipeline burying two surviving positive coefficients
under a "fragile" label it had applied to a whole table, the symmetry rule
enforced against the paper's own convenience; and the A6 correction records the
supervisor's own tenure hypothesis being refuted by direct test, with the honest
residual (positive coefficients infeasible as treatment effects, leading
confounder refuted, explanation exhausted) written into the paper rather than
smoothed over. A7 moved the headline null onto clean, pre-determined controls
after discovering that 55 per cent of the ECO stock predated the supposed
baseline, and withdrew a convergence claim that leaned on a treatment-exposed
regressor. The factual correction that the analysis is England-only, not
Britain-wide, was also made here. The paper that results is more useful than the
evaluation it replaced, and it generalises to every efficiency-conditioned
energy-poverty metric, a configuration European buildings policy is now
assembling.

## 6. The recurring methodological lesson: what public administrative data will bear

Read across the five UK survivors, the methods trio, and the withdrawals, one
lesson recurs with enough regularity to count as a genuine finding rather than a
series of local accidents. Public administrative data supports measurement results and honest
negatives far more defensibly than it supports causal claims, and a programme
that respects the distinction ends up with fewer, stronger papers.

The pattern is visible first in what died. UK-4, the green-redlining paper, had
three successive identification strategies, and all three failed the same pre-
trends test (A12): the MEES event studies, the naive 2026-announcement
difference-in-differences, and the theoretically motivated triple-difference the
referees themselves demanded, which failed its own pre-trend at F(24) = 7.62. Its
headline that the 2030 mandate cut mortgage credit had already dissolved into
cheaper houses in the North under a house-price control from the paper's own
panel. The supervisor's ruling is explicit that deferral could not rescue it,
because the failure was structural rather than a matter of an incomplete post-
window. UK-12 lost its causal and even its descriptive limb (A9): the headline
that modelled and metered energy are uncorrelated across areas was an artefact of
off-gas heating and a Simpson's paradox across 22 Welsh authorities, and its
distress contrast evaporated under a region dummy. In both cases the causal or
cross-area rank claim was the part that could not survive contact with the data's
own structure.

The pattern is equally visible in what survived, because in every case what
survived was a measured quantity or a disciplined negative, not a causal effect.
UK-1a ships a measured artefact and an audit protocol, and explicitly refuses the
survival design it cannot identify. UK-2 ships a verified census and a hazard
association whose causal attribution to the cap was withdrawn the moment the
momentum benchmark matched it. UK-7 ships measured contract cash flows and
declines to compute the credit metrics its title once promised. UK-8 ships a
protocol and a quantified negative, and states in its abstract that an n = 7
ordinal test cannot distinguish an uninformative ranking from an anti-informative
one. UK-11 ships a demonstrated null and a reflexivity theorem, and reports that
the hardship question is unanswerable at the available resolution. The honest
negative is the recurring product because the data will bear it: a null with a
confidence interval, a rank correlation with an exact permutation p-value, and a
minimum-detectable-effect calculation are all statements the register can
support, whereas a clean counterfactual for a national policy shock, at local-
authority resolution, in the presence of a saturating fiscal response, is
typically a statement it cannot.

The methods trio confirms the same pattern from a second, larger, and better-
behaved public source, and adds a corollary. On the Freddie Mac panel the real
data did not merely constrain a claim; it reframed one for the better, exactly as
it had for the UK survivors, when UK-M1 pivoted from its pre-registered marginal-
coverage story to the sharper finding that marginal coverage conceals a class-
conditional collapse. The trio's central transferable lesson is itself a
measurement point of this kind: on imbalanced credit data a marginal reliability
metric is met by the easy majority class and hides near-total failure on the
minority default class, so reliability has to be measured class-conditionally to
be believed. That is a statement the data can bear, and it is again a disciplined
measurement finding rather than a causal effect.

Two designs blocked rather than withdrawn reinforce the same conclusion from the
other side. UK-5's Flood Re birthday discontinuity (A14) was stopped at a Stage 0
identification check when the pipeline enumerated the full 23.6 million-certificate
register and found the 2009 build cutoff falls inside an unobservable construction-
age band, and UK-1b was blocked because the register carries no dissolved
companies. In both cases the documented infeasibility of a widely proposed design
is itself the modest, citable result, and the process credit is that the pipeline
ran the check, returned no, and stopped rather than forcing estimates onto an
unidentified design.

## 7. Adversarial verification as the source of trust

If the first lesson is about what the data will bear, the second is about why
anyone should believe the claims that remain. The answer is not the seniority of
the analyst or the elegance of the method; it is that every surviving claim has
been attacked, in structured layers, and lived. The programme runs a stage-gate
in which a G2 audit must name the single statistic that carries the abstract and
attack it first against the two most obvious confounds in the paper's own data,
a dedicated reference-verification pass checks that every citation supports the
specific claim attached to it, a G3 nearest-neighbour search asks explicitly who
has already done this with this data, and a G5 red team of three agents reviews
each paper as reviewers for its target journal. Where the referees conflict, the
supervisor adjudicates on the record, and the adjudications are checkable rather
than authoritative.

The distinctive feature, and the one that most supports trust in the results, is
that the adjudicating supervisor was repeatedly wrong and was corrected by the
evidence. The record documents at least four supervisor rulings overturned by a
pipeline running the very test that might have saved a preferred claim: the UK-8
inversion-robustness ratification reversed in A11 ("I am the source"); the cap-
attribution ruling for UK-2 reversed by the momentum horse race in the A10
correction; the tenure hypothesis for UK-11 refuted by direct test in the A6
correction; and an earlier UK-8 figure the supervisor relayed and the pipeline
refused. The methods trio extends the same record onto the GSE data: a red-team
referee's demanded experiment overturned UK-M1's own mechanism claim, moving it
from concept shift to a covariate shift in the defaulters' feature distribution,
and the reversal is documented rather than quietly absorbed. That correction is a
by-product of the trio's revision discipline more broadly, in which the revising
agents declined, with documentation rather than fabrication, every referee ask
that needed a pipeline run they could not execute, and then ran the highest-value
of those declined asks, which is precisely where the UK-M1 mechanism correction
originated. The protocol treats an adjudication as a hypothesis until the data
answers it, and requires agents to contradict it when it does. The most portable
rule the programme produced came from UK-12's failure (A9): every paper must
identify the single statistic that carries its abstract and attack that first,
because UK-12's construction work was rigorous but aimed at the part that was not
under threat, while the headline statistic was never tested against the obvious
off-gas confound. Rigour applied to the wrong target is not rigour. Reference
verification independently produced the same kind of correction, forcing the
correct citation of record for a green-arrears finding across three papers (A1)
and normalising, rather than silently altering, dashes inside published titles
(A2). The trustworthiness of the surviving claims is therefore not a matter of
assertion. It is the residue of a process designed to break them, and the claims
that ship are the ones the process could not break.

## 8. Five UK survivors, not twelve, plus a methods trio, and why that is correct

The governing portfolio document specified twelve to fifteen UK-anchored papers,
and the author's stated preference was for the larger number. The thesis
integrates five UK survivors, together with a three-paper methods trio built on
United States GSE data, for eight papers in all. The five is the count of UK-
anchored survivors, which is what the governing document's target concerns, and
the trio is a distinct methods contribution outside that count rather than a way
of padding it. This is not a shortfall to be apologised for; it is the correct
output of the filter described above, and the attrition is itself evidence that
the filter works.

The accounting is honest and specific. Two papers were withdrawn on evidence
after reaching analysis: UK-4, whose causal claim failed every identification
strategy (A12) and was stood down by user decision, and UK-12, whose headline was
an off-gas artefact and whose novelty claim was false because the Department's own
NEED framework had linked the datasets for years (A8, A9). Two designs were
blocked by documented data infeasibility rather than analytical failure: UK-1b
and UK-5 (A14). Several further papers never cleared data-access blockers within
the window, including UK-3, which requires secure UK Data Service registration,
and the queued UK-6, UK-9 and UK-10. The flagship EPC-by-firm distress study was
reframed into the surviving measurement paper UK-1a once the naive join was shown
to invert.

A PhD by publication is assessed on the defensibility of its claims, not the
count of its outputs. A portfolio of twelve papers in which the causal headlines
had not been attacked would be weaker, not stronger, than five papers each of
which has been through three referees and a supervisor and has had its most load-
bearing statistic tested against its most obvious confound. The programme's
willingness to withdraw UK-4 and UK-12, to reframe UK-1, and to convert UK-8 and
UK-11 from the papers they wanted to be into the papers their data would support,
is the same behaviour, applied at the level of the portfolio, that makes each
individual survivor credible. The correct number of UK-anchored papers is the
number whose claims survive adversarial verification, and that number is five;
the methods trio, having passed the same three-referee process on real large-
scale GSE data, is a further and distinct contribution that strengthens rather
than dilutes the P2 pillar and takes the portfolio to eight.

## 9. Conclusion

The five papers answer the unifying question from five positions along the same
causal chain. UK-7 measures how the transition reshapes the revenue and therefore
the project-finance credit profile of the assets that decarbonise the grid. UK-2
measures how an energy-price regime shift transmitted into the solvency of the
intermediaries that sell that energy on. UK-8 measures whether the supervisory
scenarios built to anticipate transition credit losses carried information about a
realised shock, and finds a blind spot structural to scenario-based supervision.
UK-1a measures what happens to any such estimate when it is built on an
administrative address join, and supplies the audit protocol that the other four
implicitly rely on. UK-11 measures whether the distributional indicator that
scores the transition's flagship anti-poverty subsidy can even in principle
validate it, and shows it cannot. Together they map the transition's imprint on
credit risk across the asset, the intermediary, the supervisor, the measurement
substrate, and the household.

The methods trio carries the same question, how a macroeconomic regime reshapes
credit risk and how to measure that honestly on public data, from the UK
registers onto the canonical public GSE mortgage panel, and gives Pillar 2 an
empirical spine on real large-scale data: a class-conditional reliability
collapse that marginal coverage conceals (UK-M1), a released multi-crisis
robustness benchmark (UK-M2), and a supervisor-testable explanation battery
(UK-M3), each secured by the same adversarial verification, including a mechanism
claim the trio's own red team overturned.

The connective tissue is methodological and it is the thesis's central intellectual
claim: with public data alone, the defensible contribution is honest measurement
and the disciplined negative, secured by adversarial verification, rather than the
causal effect the same data invite one to claim. The programme demonstrates this
by track record, including the record of its own reversals. That is why the UK
strand is five strong papers rather than twelve, and why the methods trio, being
real large-scale GSE work held to the same standard, strengthens rather than
dilutes that claim: the portfolio is eight papers whose surviving claims are the
ones adversarial verification could not break.
