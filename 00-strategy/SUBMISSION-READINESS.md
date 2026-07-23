# Submission readiness pack

Prepared for Kieran Zhane's PhD by publication programme. This document exists so that the candidate can submit each finished paper to its target journal without reopening any workspace or reconstructing what a red team found. It does not replace the workspaces; where this document and a workspace ever disagree, the workspace (RESULTS.md, response-to-reviewers.md, the manuscript itself) wins.

## Status warning

These thirteen papers are submission ready. None of them is submitted. None of them is published. The University of Exeter PhD by Publication route requires published works, not submission ready manuscripts sitting in a folder. A manuscript that has passed every internal quality gate this programme runs still contributes nothing to the doctorate until an editor accepts it, and most of these journals run six to eighteen month review cycles before a first decision, longer again if a revision round follows. The binding constraint on this doctorate is therefore the publication timeline, not the writing. Every week a finished paper sits unsubmitted is a week subtracted from the only clock that actually counts. Nothing below should be read as reducing the urgency of getting these thirteen manuscripts into a submission portal.

A second, related warning applies to four of the thirteen papers specifically. UK19, UK17, UK22 and UK15 have not been through the same production gates as the other nine. They have no manuscript and forward slash response to reviewers dot md, no red team folder, no visual abstract, and an empty figures directory. Their status lines read Draft for submission or G3 draft, revised after an adversarial verification pass, one gate short of the G4 formatting and G5 three referee red team the other nine completed. The underlying attacks documented in their own RESULTS.md files look rigorous, in places more rigorous than the average paper in the portfolio, but they have not had an independent adversarial read from someone who was not part of building them. Section 4 places these four later in the recommended order for exactly this reason, and the candidate should decide, before submitting any of the four, whether to commission an equivalent independent read first.

Word counts quoted throughout this document are a plain word count of the manuscript source file, including its reference list and any tables rendered as markdown. They are a proxy for length, not a journal-formatted word count; the actual submitted document, after the shared converter strips headings and renders tables and equations natively, will read shorter.

## 1. Master table

| Paper | Short title | Target journal (first choice) | Fallback ladder | Word count (approx, source file) | .docx path | Visual abstract | Headline claim as it now stands |
|---|---|---|---|---|---|---|---|
| UK01a | The registered office artefact | Data and Policy (Cambridge University Press) | none stated in the manuscript; this is the paper's second retargeting after Energy Economics and Journal of Business and Economic Statistics were tried and dropped | 14,700 | 05-paper-workspaces/UK01a-address-matching-artefact/manuscript/UK01a.docx | Yes | Joining EPC premises to Companies House on address without a concentration filter inverts the expected efficiency to insolvency gradient; filtering restores it; the inversion is reverse causality through insolvency practitioners' offices, not the mega agent addresses the title once led with |
| UK02 | Backward priced revenue rigidity | Energy Policy | Utilities Policy, then The Energy Journal | 14,900 | 05-paper-workspaces/UK02-supplier-failure/manuscript/UK02.docx | Yes | Supplier failure hazard tracks the margin between the price cap allowance and market cost, not the cap level itself; the cap specific causal attribution was overturned by a momentum horse race, so the surviving claim is generic backward priced revenue rigidity of which the cap is one instance |
| UK07 | When the wind pays back | Energy Economics (Elsevier) | none stated in the manuscript; the paper's own retargeting history considered Energy Policy and Quantitative Finance | 14,700 | 05-paper-workspaces/UK07-renewables-spv-credit/manuscript/UK07.docx | Yes | The 2019 CfD vintage has never activated its contract and earned a measured merchant deferral premium of 40.5 million pounds while burning contract term; the paper computes no credit metrics anywhere, a framing correction from an earlier withdrawn title |
| UK08 | Backtesting the CBES climate stress test | Journal of Financial Stability | Energy Economics, then Climate Policy | 14,600 | 05-paper-workspaces/UK08-scenario-backtest/manuscript/UK08.docx | Yes | The Bank of England's CBES Late Action sectoral ranking was not positively informative about realised 2021 to 2024 insolvency stress; the aggregate shock fell on low energy intensity consumer services rather than the flagged sectors because targeted energy bill support shielded them, an endogenous policy blind spot |
| UK11 | Retrofitting the metric | Ecological Economics | Energy Economics, then Energy Policy | 15,700 | 05-paper-workspaces/UK11-retrofit-resilience/manuscript/UK11.docx | Yes | ECO retrofit delivery is strongly targeted at deprived areas but the official fuel poverty indicator cannot separate genuine welfare improvement from definitional reclassification; the full battery estimate is a precise null that survived an independent adversarial re-attack (reproduction, clustered bootstrap, calibrated simulation) |
| UKM1 | Marginal coverage is not reliability | European Journal of Operational Research | International Journal of Forecasting, then Decision Support Systems (ladder inferred from the workspace's own scoping document; the manuscript's front matter names only EJOR) | 12,500 | 05-paper-workspaces/UKM1-conformal-credit/manuscript/UKM1.docx | Yes | Split conformal default prediction sets keep marginal coverage across every macroeconomic regime boundary but conceal a default class coverage collapse of 14 to 45 points; the mechanism was corrected from concept shift to a covariate shift in defaulters' own feature distribution, repaired by in regime recalibration |
| UKM2 | CreditShift | International Journal of Forecasting | European Journal of Operational Research, then NeurIPS Datasets and Benchmarks track as a visibility complement, not a thesis paper | 10,900 | 05-paper-workspaces/UKM2-creditshift-benchmark/manuscript/UKM2.docx | Yes | CreditShift ships as a licence compliant build recipe, not a dataset; default class coverage degrades across every regime boundary while marginal coverage misleadingly rises, and boosted trees form one robust cluster rather than a single winner, a framing the red team specifically downgraded from leaderboard language |
| UKM3 | Explanations a supervisor can test | European Journal of Operational Research | Decision Support Systems, then International Journal of Forecasting | 16,000 | 05-paper-workspaces/UKM3-xai-battery/manuscript/UKM3.docx | Yes | On a real pre crisis to financial crisis retrain, adverse action recourse collapses beyond estimation noise for a scorecard and a neural network but is only borderline for a gradient boosted tree, a distinction the red team demanded be stated explicitly rather than pooled into one number |
| UKM4 | What a multistate mortgage model can and cannot learn | International Journal of Forecasting | European Journal of Operational Research | 7,000 | 05-paper-workspaces/UKM4-mortgage-multistate/manuscript/UKM4.docx | Yes (the only figure file in the workspace) | No substantive mortgage modelling finding is claimed; the paper reports four diagnostic constraints on what this public panel can establish plus one positive result, that the current to early delinquency transition discriminates consistently across every regime; the original headline was retracted twice by the pipeline's own gates before this framing survived |
| UK19 | How much of IFRS 9 stage 2 is a bank trait | Journal of Financial Stability | Journal of Banking and Finance, then Journal of Financial Intermediation | 17,100 | 05-paper-workspaces/UK19-ifrs9-stage-discretion/manuscript/UK19.docx | No | A persistent bank level staging style component survives portfolio and credit quality confounds and home supervisor fixed effects, but is reported as an interval, 0.318 to 0.865, not a point, and stated explicitly as an upper bound on discretion rather than evidence of it |
| UK17 | The price of a fresh start | Journal of Banking and Finance | Journal of Financial Stability, then Fiscal Studies | 17,000 | 05-paper-workspaces/UK17-dro-fresh-start/manuscript/UK17.docx | No | Abolishing the 90 pound debt relief order fee produced 9,091 excess orders in the following twelve months, 24.7 per cent above a modelled counterfactual; the sign and persistence survive a full attack battery but the magnitude is weakened and one supporting claim about the official insolvency total was withdrawn outright |
| UK22 | Who holds the queue | Energy Policy | Energy Economics, then Utilities Policy | 14,500 | 05-paper-workspaces/UK22-zombie-queue/manuscript/UK22.docx | No | Of 691.37 GW of contracted transmission queue capacity, the share held by negligible substance entities survives a pre-specified group affiliation carve-out at 7.44 per cent, weakened from a naive 15.52 per cent; three supporting claims from an earlier draft were withdrawn outright once a single developer's exits were found to be driving them |
| UK15 | Who receives heat pump subsidy in England | Energy Policy | Ecological Economics, then Energy Economics | 14,400 | 05-paper-workspaces/UK15-heat-pump-incidence/manuscript/UK15.docx | No | The headline concentration index against deprivation is a well powered null and the index against property value, though positive, collapses once gas grid access and rurality are controlled for; both original indices are judged not identified as subsidy incidence statistics, an overturned verdict the paper reports rather than repairs |

Note on the methods quartet and the Freddie Mac licence. UKM1, UKM2, UKM3 and UKM4 are the four papers built on the Freddie Mac Single Family Loan Level Dataset. Freddie Mac's user agreement permits academic use and publication of derived, aggregate results but prohibits redistributing the underlying rows. All four papers comply by releasing code that rebuilds the analysis panel from a reader's own licensed download rather than releasing any loan level data; no row is written anywhere in any of the four workspaces. This is stated explicitly in the manuscript text of UKM1, UKM2 and UKM4. UKM3 states the same position only in its internal RESULTS.md and draft status file, not in the manuscript itself; this is listed as a gap to close in Section 2 below.

## 2. Per paper detail

Files to upload, below, means what should actually go into a fresh journal submission: the manuscript file, any material the portal specifically asks for, and a data availability statement. It does not include response-to-reviewers.md, the red team folder, RESULTS.md, DRAFT-STATUS.md, SPEC.md, STAGE0.md or NOVELTY-GATE.md. Those are this programme's own internal quality assurance trail, not journal-facing documents; submitting them to a journal that has not yet reviewed the paper would misrepresent the paper's history. They are listed under a separate heading, internal audit trail, in case the candidate wants them to hand for their own reference or in the rarer case a journal invites supplementary material documenting the verification process.

### UK01a. The registered office artefact

Abstract carrying statistic. Naive join, band A odds ratio 2.518 against an independent and identically distributed p value below 10 to the power minus 73, collapsing to p equals 0.092 under premises clustered standard errors. Filtered join (addresses hosting five or fewer companies), band A odds ratio 0.466, clustered 95 per cent interval 0.271 to 0.799; band F odds ratio 2.034, clustered interval 1.380 to 2.999.

Attack and outcome. Address clustered standard errors, applied as the paper's own diagnostic, overturn the naive model's apparent significance entirely while the filtered model survives clustering essentially unchanged. A threshold sensitivity sweep and a targeted removal of three insolvency practitioner addresses out of 2.7 million confirm the mechanism directly.

Claims withdrawn at red team. The original mechanism, that well rated agent buildings host high insolvency shell companies, is explicitly falsified and withdrawn. A claimed monotone attenuation of the gradient as the address filter relaxes is corrected; the true path is flat until the practitioner hub addresses enter, then jumps. Listwise deletion on missing sector codes, which had deleted events non-randomly, is reversed.

Limitations a referee will raise first. Firm level survival is not identified because the Companies House snapshot contains no dissolved companies, so both the risk set and the events are conditioned on survival. The matched sample is a selected population, firms whose registered office is also their trading premises. No causal claim about the 2021 to 2024 energy shock is attempted or available.

Files to upload. manuscript/UK01a.docx; the five figures embedded in it; a data availability statement drawn from the manuscript's own Data and code availability section, naming the EPC register, Companies House Basic Company Data, the Gazette and ONS energy intensity accounts, all open data requiring no registration.

Internal audit trail (not for upload). RESULTS.md; references/verified.csv and VERIFICATION-REPORT.md; manuscript/response-to-reviewers.md; manuscript/red-team/ (three referee reports); data/raw/MANIFEST.md.

### UK02. Backward priced revenue rigidity

Abstract carrying statistic. Hazard ratio 2.73, 95 per cent interval 1.95 to 3.82, p equals 4.9 times ten to the minus 9, per 500 pounds a year of margin decrease; the same gradient measured excluding the entire 2021 to 2022 crisis window is 1.66 to 1.68, p below 0.001.

Attack and outcome. A momentum benchmark built with no reference to the price cap at all fits at least as well in every specification, including the cap era alone, and the cap's own regulatory specific residual is a precise null, hazard ratio 0.90, p equals 0.70. This overturns the cap specific causal attribution the paper originally led with. The underlying margin mechanism itself survives every adversarial test applied, including strengthening under a composition and frailty control.

Claims withdrawn at red team. The original title and its cap specific causal claim are withdrawn. A mediation reading of the joint hazard model's coefficients is withdrawn. A claim that the April and October 2022 cap resets prevented a second failure wave is corrected; the resets did raise the allowance, but the calm that followed is better explained by exhaustion of the pool of thinly capitalised entrants.

Limitations a referee will raise first. One episode, the 2021 to 2022 crisis, supplies most of the identifying variation across forty quarters. The cap versus fixed tariff apportionment cannot be resolved because the regulator's own data aggregate away per supplier tariff shares. The named supplier survival subsample suffers a notability selection favouring incumbents.

Files to upload. manuscript/UK02.docx; three embedded figures; a data availability statement covering the Ofgem data portal series and the released supplier failure census csv.

Internal audit trail. RESULTS.md; audit/AUDIT.md; references/verified.csv; manuscript/response-to-reviewers.md; manuscript/red-team/.

### UK07. When the wind pays back

Abstract carrying statistic. Deferral premium 40.5 million pounds realised to date, bounded 40.5 to 66.4 million pounds under one stated attribution assumption; capture ratio for CfD wind down from roughly 1.00 to 1.02 in 2017 to 2018 to 0.88 to 0.92 by 2024 to 2026, with the output price covariance term carrying 98 per cent of that trend for offshore wind and 81 per cent for onshore.

Attack and outcome. This is a measurement paper without a single hypothesis test; the equivalent attack is an independent recomputation of fifteen referee expected values, of which eleven were confirmed and four rebutted. A referee's speculative option value estimate is overturned by measurement, the real figure being roughly two orders of magnitude smaller. A referee's claim that the capture ratio decline is purely mechanical is rebutted through the covariance decomposition, though the referee's underlying caution about identification survives in weakened form.

Claims withdrawn at red team. The paper's earlier framing and title, built around renewables fleet credit risk, are withdrawn in full; no credit metric is computed anywhere in the paper. A referee proposed debt service coverage bridge was declined on integrity grounds because it would require fabricated capital structure inputs. An earlier claim that the fourth allocation round was the first vintage to price below market is flagged in the text itself as false and corrected.

Limitations a referee will raise first. The capture ratio decline is located but not causally identified; the covariance measure cannot separate a more concentrated generation profile from prices falling because the fleet itself generates more. The deferral premium rests on one attribution assumption about a shared project's ownership share. No project level credit linkage is attempted.

Files to upload. manuscript/UK07.docx; eight embedded figures; a data availability statement covering the LCCC data portal, Elexon Insights and BMRS data, and the DESNZ Renewable Energy Planning Database.

Internal audit trail. RESULTS.md; audit/AUDIT.md; references/verified.csv; manuscript/response-to-reviewers.md; manuscript/red-team/.

### UK08. Backtesting the CBES climate stress test

Abstract carrying statistic. Spearman correlation minus 0.321 across seven published sectors, exact null probability 0.249; the sign reverses to plus 0.14, p equals 0.76, under sector specific pre-trend counterfactuals.

Attack and outcome. The paper's own Rev 2 and Rev 3 headline, a claimed robust directional inversion holding across every variant, was overturned by sector specific pre-trend baselines and insolvency rate per active company baselines and has been deleted from the paper. What now stands is the rebuilt, bounded restatement, a negative finding that the ranking was not positively informative, not a claim that survived a further attack.

Claims withdrawn at red team. Robust across every variant is deleted. A claim that the correlation was never positive across all computed variants is corrected, since the No Additional Action scenario is positive in three official definition variants. A previously cited minus 0.64 correlation figure is decomposed and corrected. The paper's title changed from The First Backtest to the current title once a prior confrontation of scenario and realised prices was found in the literature.

Limitations a referee will raise first. Only seven published sectors exist, so every correlation is statistically insignificant by construction; the claim is absence of positive information, not a signed magnitude. The sign itself is not identified, since it reverses under an equally defensible alternative baseline. The paper tests a thirty year bank book impairment projection against three and a half years of realised firm insolvencies, never quite the same object.

Files to upload. manuscript/UK08.docx; four embedded figures; a data availability statement covering Insolvency Service company insolvency records, ONS energy intensity accounts and DESNZ quarterly energy prices. Note that the Bank of England's own CBES results file is marked not open government licence in the workspace's data manifest and must not be redistributed; only the authors' own digitised values, released as a processed csv with attribution, should accompany the paper.

Internal audit trail. RESULTS.md; audit/AUDIT.md; references/VERIFICATION-REPORT.md; manuscript/response-to-reviewers.md; manuscript/red-team/.

### UK11. Retrofitting the metric

Abstract carrying statistic. Targeting correlation 0.70 between delivery and deprivation. Full within authority panel estimate on region by year and area deprivation by year fixed effects, plus baseline fuel poverty by year, is a precise null, coefficient plus 0.075, standard error 0.191, 95 per cent interval minus 0.300 to plus 0.451, sitting outside the 0.87 to 3.88 percentage point band that pure definitional reclassification alone would predict.

Attack and outcome. The null was built by progressively cleaner controls in the first red team round, then handed to an independent econometrician referee in a second round who reproduced it by an independent full dummy regression, ran a nine hundred and ninety nine draw authority clustered bootstrap, and ran a calibrated adversarial simulation testing whether true effects of minus 1.0 or minus 1.31 percentage points would have been recovered had they existed. The null survived every one of these attacks; both simulated true effects were recovered when actually present.

Claims withdrawn at red team. An apparent positive coefficient once read as a convergence signature is withdrawn; it was an artefact of conditioning on a baseline fuel poverty control that was itself contaminated by pre-existing treatment. A tenure composition explanation proposed by the supervisor for two positive and unexplained possession law coefficients was tested directly and refuted; those two coefficients remain reported as unexplained residual confounding, not as a finding about evictions.

Limitations a referee will raise first. Every estimate is a local authority level aggregate; no household level welfare effect follows, and the possessions null in particular has very little power at household level. The outcome itself is a modelled small area estimate constrained to regional totals, not a direct household count. The two way fixed effects estimator places most of its weight on the always treated authorities that the paper's own group time design excludes, so neither estimator alone describes the effect of the programme.

Files to upload. manuscript/UK11.docx; five embedded figures; a data availability statement covering DESNZ household energy efficiency and fuel poverty statistics, Ministry of Justice possession statistics, the English Index of Multiple Deprivation and ONS Census and Family Spending tables. Note the manuscript states an archival DOI will be minted at submission; the candidate should mint this before or at the point of submission, since the text already promises it.

Internal audit trail. RESULTS.md; audit/AUDIT.md; references/verified.csv; manuscript/response-to-reviewers.md; manuscript/red-team/ (six reports across two rounds). Also worth the candidate's attention, purely as housekeeping: the workspace README still reads Stage gate G3 in progress, which understates the paper's actual G5 complete status and should be corrected so it does not confuse a later reader, though it has no bearing on the manuscript itself.

### UKM1. Marginal coverage is not reliability

Abstract carrying statistic. Default class coverage at a 0.90 nominal target, averaged over eight seeds: pre-crisis 0.911, financial crisis 0.745, post-crisis calm 0.533, Covid 19 0.440, 2022 rate shock 0.600, against a marginal coverage that stays at or above 0.90 throughout.

Attack and outcome. An eight seed Monte Carlo repetition of the collapse survives; every out of time regime's interval sits below the calibration era control. A dedicated mechanism test, applying weighted conformal prediction to the defaulter class specifically, overturns the paper's own earlier claim that the mechanism was a concept shift in the probability of default; reweighting repairs coverage, which is the signature of a covariate shift in defaulters' own feature distribution instead. A spill free horizon check confirms the calm era calibration reading holds.

Claims withdrawn at red team. The concept shift mechanism claim is retracted in full and replaced with the covariate shift finding above, following a referee's direct challenge across three review rounds. A table mislabelled one column as marginal coverage when it in fact reported a conditional predictor's own marginal figure; corrected. A claim to be working on the full 48.6 million loan population is corrected to a stratified sample, after a referee asked whether representativeness had been checked.

Limitations a referee will raise first. The Covid 19 regime is confounded by CARES Act forbearance suppressing realised defaults, which the paper states plainly rather than treating as clean regime variation. A conformalised lifetime probability of default survival band fails to deliver a usable interval for rare events and is reported as an open limitation, not folded quietly into a robustness appendix. Headline tables are single seed point estimates with binomial confidence intervals.

Files to upload. manuscript/UKM1.docx; three embedded figures; a data availability statement stating that the Freddie Mac Single Family Loan Level Dataset is used under a licence prohibiting redistribution of rows, and that only aggregate results are released, with code provided to rebuild the panel from a reader's own licensed download.

Internal audit trail. results/gse_coverage.json and three companion result files; references/verified.csv (twenty one references, verified); manuscript/response-to-reviewers.md. One item needing the candidate's attention before submission, not a scientific issue: the manuscript's own front matter status line still reads G2-real draft, a label that predates the completed three referee red team documented in response-to-reviewers.md and the fully verified reference list. This line is stripped from the converted docx automatically and so does not appear in the submitted file, but it should be corrected in the source markdown so the internal record is not misleading.

### UKM2. CreditShift

Abstract carrying statistic. Representative gradient boosted model, default class coverage at alpha equals 0.1: calibration era control 0.931, financial crisis 0.763, post-crisis calm 0.451, Covid 19 0.321, rate shock 0.520.

Attack and outcome. Wilson interval bounds confirm the macro level collapse survives an order of magnitude beyond seasonal noise. A six seed split and refit re-run confirms the collapse again; every crisis regime interval's upper bound sits below the control interval's lower bound. A regime subset stability check confirms the two tier separation between boosted trees and the logistic and neural baselines, but shows the ordering within the boosted tree cluster itself is not stable, so a claimed single winner does not survive and the paper's own framing was downgraded from leaderboard to reference ranking.

Claims withdrawn at red team. The most serious point a referee raised, that the shipped split building code actually contradicted the paper's own reported results, was accepted in full and the code corrected at the source. A claim of byte identical reproduction from any licensed download was an overreach and is now scoped correctly: the split logic reproduces byte identically, but the reference numbers themselves are sample based and merely regenerate deterministically. A claim that recalibration is inherently dangerous is corrected to a specific stale threshold pipeline mismatch.

Limitations a referee will raise first. Covid 19 is a measurement confound, not a clean shock, because of CARES Act forbearance. The rate shock regime is truncated to only the first three quarters of 2022 at this data release, an early read rather than the mature shock. Regime boundaries are an analyst's dated choice, not something Freddie Mac itself labels.

Files to upload. manuscript/UKM2.docx; three embedded figures; SPLITS.md as supplementary documentation of the versioned split rule if the journal accepts supplementary code documentation; a data availability statement, which the manuscript itself already states clearly in Section 3.1, that Freddie Mac prohibits row redistribution and that CreditShift ships a recipe rather than data.

Internal audit trail. results/creditshift_gse.json and companion files; references/verified.csv (fifteen references, verified); manuscript/response-to-reviewers.md.

### UKM3. Explanations a supervisor can test

Abstract carrying statistic. Scorecard recourse survival falls from 0.943 under a within pre-crisis bootstrap baseline to 0.514 under a real pre-crisis to financial crisis retrain, a regime drop of about eighteen bootstrap standard deviations. The equivalent drop is about six standard deviations for a neural network and only about two, recharacterised as suggestive rather than decisive, for a gradient boosted tree.

Attack and outcome. A within pre-crisis bootstrap baseline isolating pure estimation variance shows the regime effect on recourse survives decisively for the scorecard and the neural network but is only borderline for the gradient boosted tree. A threshold neutralisation attack, matching reject rates across the regime boundary to separate an operating point shift from genuine reordering, weakens the raw collapse, about a third to a bit under half of it is attributable to the threshold shift alone, but a threshold independent collapse of 0.125 to 0.253 survives.

Claims withdrawn at red team. The gradient boosted tree's recourse effect is recharacterised from decisive to suggestive everywhere it appears, after a referee computed it sits exactly at the two sigma boundary. A strong claim that the model's logic changed is walked back to a narrower claim about operating point and recourse survival. A claimed point of difference against the nearest competing paper, that this paper alone tests counterfactual robustness under retraining, is conceded as invalid once that competitor's own coverage of the same ground was found; the delta was narrowed to the type of distribution shift studied.

Limitations a referee will raise first. The empirical headline rests on one regime boundary, pre-crisis to financial crisis, not yet replicated on Covid 19 or the 2022 rate shock. The bootstrap baseline for the recourse arm used eight retrains rather than the ten originally planned, disclosed in the text, with consequences confined to the already borderline gradient boosted tree result. The regime arm does not separate a change in loan origination mix from a genuine conditional shift in model behaviour, left as future work.

Files to upload. manuscript/UKM3.docx; three embedded figures; a data availability statement. This is the one genuine gap among the four Freddie Mac papers: the manuscript itself contains no explicit sentence stating the no redistribution licence position, unlike UKM1 and UKM2. The position is stated only in RESULTS.md and the draft status file. The candidate should add one sentence to the manuscript's data availability section before submission, matching the wording already used in the other three papers, so the point is not left implicit in a journal facing document.

Internal audit trail. results/xai_temporal_gse.json and code/battery_report.json; references/verified.csv (fourteen references, verified); manuscript/response-to-reviewers.md. As with UKM1, the manuscript's own front matter status line still reads G3 draft, predating the completed red team; correct the source markdown before relying on it as a status reference, though again this line does not appear in the converted docx.

### UKM4. What a multistate mortgage model can and cannot learn

Abstract carrying statistic. The current to early delinquency transition discriminates at an area under the curve of 0.745 to 0.843 for every model family across every regime, with a calibration index moving by at most 0.0008 for the boosted family, though by 0.0094 for the linear family. On the rarer credit event transition, three model families disagree by 0.26 of area under the curve on identical rows, 0.491 to 0.498 for a gradient boosted hazard against 0.627 to 0.757 for a neural hazard.

Attack and outcome. This paper's organising claim was overturned twice by its own pipeline, a pattern unique in the portfolio. A first red team round of three referees plus an independent audit of over three hundred numbers found that the original headline, that pooled calibration passes while transition specific calibration on the exit from forbearance fails by a factor of sixteen, could not be submitted as framed; the underlying fields defining that state are barely populated before 2014, and the claim was withdrawn wholesale to an appendix. A second round, on the rebuilt paper, caught the authors repeating the identical class of error in miniature on a different claim, that the data carry no ranking information on rare transitions, when in fact one estimator among three does rank them; corrected to an estimator dependence finding.

Claims withdrawn at red team. The entire pooled versus transition specific factor of sixteen headline is now confined to an appendix. A claimed composition inversion across the financial crisis is reinterpreted as a recording instrument change rather than a change in borrower behaviour. A portfolio loss cancellation claim, that losses under an alternative assumption were within two per cent of a baseline, is corrected to 2.43 per cent and shown to hold for only one of three model families; it is not carried as a headline result. The instrument change date is corrected from 2011 to 2014. A citation was corrected from An et al to Calem, Jagtiani and Maingi (2021) after reference verification.

Limitations a referee will raise first. All three model families share one design matrix, so agreement across them bounds functional form dependence only, not whether the underlying covariates are themselves adequate. The panel equal weights eight thousand loans a quarter, which distorts time composition for any level estimate. Models are frozen at a single point and never refit, unlike models as actually maintained in practice.

Files to upload. manuscript/UKM4.docx; the single visual abstract figure, the only figure file in the workspace; a data availability statement confirming the Freddie Mac licence position and that only a code recipe, not rows, is released. One point the candidate should be aware of, not a manuscript defect but worth knowing: a git commit message in this workspace's history describes a spatial and portfolio loss result as both reinforcing the headline. The manuscript's own Section 5.6 and the response to reviewers file are more conservative and more accurate than that commit message; the portfolio loss arm is not carried as a result and only the spatial arm survives, as a secondary, non-exploitable finding. Use the manuscript's own wording, not the commit message, if summarising this paper anywhere. The candidate may also want to check the International Journal of Forecasting's length norms before submission; at roughly seven thousand words this is the shortest paper in the portfolio by a wide margin, and the fallback, European Journal of Operational Research, may in fact suit a four constraint diagnostic paper better than a forecasting journal's usual empirical format.

Internal audit trail. RESULTS.md (records the pre-reframe analysis and is now superseded on the headline number, do not quote its forbearance exit figures); RED-TEAM-VERIFICATION.md; NOVELTY-GATE.md; manuscript/response-to-reviewers.md (two rounds); references/verified.csv.

### UK19. How much of IFRS 9 stage 2 is a bank trait

One gate behind the other nine papers in this pack: no response-to-reviewers.md, no red team folder, no visual abstract, and an empty figures directory (the paper is carried entirely by markdown tables in text, not charts). The attack sequence below is narrated directly in the manuscript's own abstract and in RESULTS.md, and a separate adversarial verification pass checked two hundred and eighteen individual claims against the pipeline and corrected five, which is the closest this paper has to a red team record, but it has not had a fresh three referee round from outside the pipeline that built it.

Abstract carrying statistic, full chain. Quarter effects only, style share of variance 0.865. After the pre-specified confound attack (portfolio composition and observed credit quality), 0.551, delete one bank jackknife 95 per cent interval 0.379 to 0.724, a 76.9 per cent reduction in persistent variance. Adding home supervisor fixed effects, 0.475, a difference from 0.551 that a jackknife standard error of 0.058 cannot resolve, p equals 0.187. Restricting to the 93 banks reporting in at least sixteen of twenty two quarters, the binding constraint on the whole exercise, 0.318. The paper reports the interval 0.318 to 0.865, explicitly not a point estimate.

Attack and outcome. The manuscript states its own verdict directly: the attack outcome is weakened, not overturned, and the weakening is severe. The persistent component validates out of time, a split half correlation of 0.918 before the attack falling to 0.612 after it, against a randomisation null whose maximum over a thousand draws is 0.324.

Claims withdrawn or restated. An earlier framing that the stage 2 share is roughly twice as persistent a bank characteristic as objective deterioration measures is withdrawn and replaced with a signal to noise framing, since the stage 2 share's persistent component is not larger in absolute terms, it simply carries much less quarterly noise. A look ahead leak in the first stage estimation understated the split half correlation, corrected from 0.591 to 0.612. The minimum detectable effect benchmark was changed from the full panel's trimmed mean to the evaluation sample's own mean, changing a quoted share from 5.5 to 7.2 per cent.

Limitations a referee will raise first. The portfolio controls are 90.6 per cent between bank by variance on average, so removing them mechanically absorbs much of what a genuine bank fixed effect would remove regardless of whether the content is actually discretion; the lower end of the interval cannot be causally separated from this control absorption. Individual rungs of the specification ladder are imprecise, the step from 0.551 to 0.475 is not statistically resolvable, so a referee should be pointed at the interval and not at any single number in it. The capital and discretion channel cannot be tested because the transparency data give a capital level, not a headroom over a binding requirement, and manager style cannot be separated from institutional style because no manager identifiers exist in this data.

Files to upload. manuscript/UK19.docx; a data availability statement, which the manuscript's own appendix already states, that every number can be recomputed by anyone from the published EBA transparency exercise files, byte counts and checksums recorded in the workspace's data manifest. No figures exist to accompany the submission; the candidate should decide whether to build at least one summary figure before submission, since referees at this journal will expect at least one.

Internal audit trail. RESULTS.md; data/raw/DATA-MANIFEST.md; references/verified.csv.

### UK17. The price of a fresh start

One gate behind the other nine papers, on the same basis as UK19: no response to reviewers file, no red team folder, no visual abstract, empty figures directory.

Abstract carrying statistic. 9,091 excess debt relief orders in the twelve months following the fee's abolition on 6 April 2024, 95 per cent interval 7,409 to 10,864, 24.7 per cent above a modelled counterfactual, or 758 orders a month; persistence to twenty seven months is 804 orders a month.

Attack and outcome. RESULTS.md records an explicit three part verdict: survives on sign and persistence, weakened on magnitude, and one supporting claim withdrawn outright. A trend and seasonality sweep across eleven one at a time perturbations of the fitting window and trend order ranges from 2,605 to 11,896 excess orders; the least favourable single window cannot reject zero. Six placebo tests average 1.4 per cent, with three of six unable to exclude zero.

Claims withdrawn at red team. A claim that 58 per cent of the official published rise in insolvencies was fee attributable, implying the published series overstated distress by a factor of about 2.4, is withdrawn outright; it assumed substitution effects from other debt relief routes were exactly zero, which the data do not support. A falsifiability rule used to screen candidate counterfactuals was described as pre-committed but appears in none of the paper's own pre-registration documents and correlates strongly with the estimate it is supposed to screen; it is relabelled a post hoc diagnostic rather than a pre-specified rule.

Limitations a referee will raise first. This is an incidence and take up measurement, not a welfare evaluation; no debtor benefit or creditor loss is estimated anywhere. There is no untreated England and Wales comparison group, so every estimate rests on one modelled counterfactual or another, twenty seven of which are reported rather than the most favourable one alone. Individual voluntary arrangement termination rates are not published, so the paper's provider level analysis is scoped to registrations only, not outcomes.

Files to upload. manuscript/UK17.docx; a data availability statement covering the Insolvency Service's individual insolvency statistics and the English Index of Multiple Deprivation, all direct open downloads. No figures exist; consider whether at least one time series chart of the fee abolition event should be built before submission.

Internal audit trail. RESULTS.md; SPEC.md; STAGE0.md; data/raw/DATA-MANIFEST.md.

### UK22. Who holds the queue

One gate behind the other nine papers, on the same basis as UK19 and UK17.

Abstract carrying statistic. Of 691.37 GW of contracted transmission connection capacity, the share held by standalone entities with negligible substance filings is 7.44 per cent, 51.43 GW, on the primary detector after a pre-specified group affiliation carve-out, against a naive uncorrected figure of 15.52 per cent. Under the least favourable, maximal carve-out the figure falls to 4.17 per cent, 28.81 GW, just above the paper's own pre-specified overturn threshold.

Attack and outcome. The manuscript states the verdict directly: the group affiliation carve-out weakens the naive statistic to roughly half its raw value, and the paper is explicit that this must be restated rather than quietly footnoted. This is the most heavily self-corrected paper in the pack: three separate supporting claims from an earlier draft are withdrawn outright, not merely weakened, once the pipeline traced fourteen of the residual population's seventeen exits to a single developer.

Claims withdrawn at red team. A claim that the carve-out was behaviourally validated, because carved-out entities exit the queue at a low rate while the residual exits at over three times that rate, is withdrawn in full; excluding one company from the residual population reverses the comparison entirely. A claimed positive queue-exit result for a middle capitalisation tier is withdrawn; it inverts on removing the same single company and is now reported as a null. A claim that the exit gradient is stronger for developers aged three to five years is withdrawn; it was an artefact of measuring age at the end of the panel rather than at the time a company was actually at risk.

Limitations a referee will raise first. Filing status is a signal of counterparty capitalisation only; it is explicitly not validated here as a predictor of whether a project is ever actually built. The cross section cannot separate developer capitalisation from entrant cohort, since thin capacity and post-2023 queue growth are substantially the same capacity. No causal claim is made about the Gate 2 reform, because the relevant field exists in only one snapshot of the data.

Files to upload. manuscript/UK22.docx; a data availability statement covering the NESO Transmission Entry Capacity Register, the DESNZ Renewable Energy Planning Database, Companies House data and the Gazette event feed, all open downloads. No figures exist.

Internal audit trail. RESULTS.md; SPEC.md; STAGE0.md.

### UK15. Who receives heat pump subsidy in England

One gate behind the other nine papers, on the same basis as the three papers above.

Abstract carrying statistic. Household weighted concentration index of Boiler Upgrade Scheme era heat pump adoption against deprivation, plus 0.0173, 95 per cent bootstrap interval minus 0.0005 to plus 0.0357, a well powered null at a minimum detectable effect of 0.0255. The equivalent index against property value is clearly positive, plus 0.1596, but falls to plus 0.0105 to plus 0.0157 once gas grid access and rurality are controlled for, no longer distinguishable from zero on an independently constructed gas measure.

Attack and outcome. RESULTS.md states the verdict directly: neither index survives as a distributional statement. This is the one paper in the pack whose pre-specified attack overturns its own headline outright rather than weakening it; no repaired headline is constructed afterwards, the paper reports the null and the reason the index cannot answer the question it was built to answer, that the numerator is a certificate lodgement rather than a verified installation, and lodgement itself is unevenly distributed by deprivation.

Claims withdrawn at red team. The introduction's own claimed novelty, to be the first census scale measurement of this kind and the first to quantify subsidy incidence, and a claim that no public distributional monitoring of the scheme exists, are dropped once three prior sources were found already answering the incidence question; this is disclosed candidly in the paper's own text rather than removed quietly. A claim that a comparator benchmark index is an order of magnitude larger than the heat pump indices is withdrawn; true only against the near zero aggregate index, not against the largest heat pump specific indices reported. A quoted confidence interval in the abstract was corrected after it was found to breach the paper's own rule for which of two computed intervals to quote.

Limitations a referee will raise first. No causal claim is made anywhere in the paper. The design cannot separate the subsidy scheme's own contribution to adoption from a predecessor subsidy, social landlord retrofit activity, or unsubsidised installation, because no open property level record of scheme vouchers exists. The adoption measure itself, a certificate lodgement, carries large and only partially offsetting false positive and false negative error.

Files to upload. manuscript/UK15.docx; a data availability statement, which the manuscript already states explicitly in its own section 3.6, covering the domestic EPC registers for England, Wales and Scotland, DESNZ scheme statistics, the Index of Multiple Deprivation and HM Land Registry price paid data. No figures exist.

Internal audit trail. RESULTS.md; SPEC.md; STAGE0.md; results/redteam_fixes.json.

## 3. What the candidate must do

The items below are actions only the candidate can take; nothing here can be done by an agent on the candidate's behalf.

Applies to all thirteen papers.

1. Create or log into each target journal's submission portal account. Each of the ten distinct target journals in this pack (Data and Policy, Energy Policy, Energy Economics, Journal of Financial Stability, Ecological Economics, European Journal of Operational Research, International Journal of Forecasting, Journal of Banking and Finance) runs its own portal; none of this can be prepared in advance from the manuscript workspace.
2. Supply an ORCID identifier and confirm the affiliation line. Every manuscript's author block currently reads Kieran Zhane, Independent Author. Confirm this is how the candidate wants to appear at each journal, and link an ORCID record if one exists or create one.
3. Confirm the author declaration at each portal: originality, sole authorship, no conflicts of interest, no funding to declare (or the correct funding statement if this has changed), and that the paper is not under consideration elsewhere. This is a signature the candidate alone can give.
4. Suggest or exclude referees where the portal asks for this. Several of these journals require named suggested reviewers with working contact details; no agent can supply real people's names and emails without the candidate's own judgement.
5. Upload or paste the data availability statement into the portal's own field, using the wording already present in each manuscript's data and code section as the base text, adjusted to whatever structured format the specific portal requires.
6. Make the project's code repository actually public, or archive a versioned snapshot with a citable identifier through Zenodo or the Open Science Framework, before submitting. Several manuscripts state that every number reproduces from the open pipeline in the project's code directory. An unauthenticated check of the repository during this pack's preparation returned a not found response, meaning the repository is either private or not published at the address the manuscripts imply. This is worth fixing before any editor or referee tries to follow the reproducibility claim and cannot.
7. Decide on preprint timing. The programme's own strategy calls for preprinting everything on SSRN or arXiv to establish priority while under review; journal policies differ on whether a preprint must be disclosed at submission or updated after acceptance, and this is a per-journal decision only the candidate can make at the point of submitting.

Paper specific additions.

UKM1, UKM2, UKM3, UKM4. Confirm the licence position explicitly in the portal's own data availability field, not only in the manuscript text: the Freddie Mac Single Family Loan Level Dataset is used under a licence that permits publication of aggregate, derived results but prohibits redistributing the underlying rows, and the candidate is releasing a code recipe that rebuilds the analysis from a reader's own licensed download rather than releasing any data file. Most portals have a specific field or checkbox for exactly this situation and will not accept a bare statement that data are available on request.

UKM1 and UKM3. Before submission, correct the status line in each manuscript's own front matter (it currently reads a gate earlier than the paper's actual, completed state) and, for UKM3 only, add one explicit sentence to the manuscript's own data availability section stating the same no-redistribution licence position that UKM1 and UKM2 already state in text. Both are small edits to the source markdown, not scientific changes, and neither line survives into the converted docx regardless, but both should be corrected so the internal record matches reality.

UK11. Mint the archival DOI that the manuscript's own data and code availability section already promises will exist at submission, before submitting, so the manuscript's own text is true at the moment it is filed.

UK19, UK17, UK22, UK15. Decide, before submitting any of these four, whether to commission an independent adversarial read equivalent to the three referee red team the other nine papers received. None of this can be delegated; it is a judgement about how much residual risk the candidate is willing to carry into a live journal submission on papers that have, so far, only ever been checked by the same pipeline that built them.

## 4. Recommended submission order

Three same first-choice-journal clusters exist in this portfolio and should not be sent together. Energy Policy is the first choice for three papers, UK02, UK22 and UK15. The Journal of Financial Stability is the first choice for two, UK08 and UK19, with a third, UK17, naming it as a fallback. The International Journal of Forecasting is the first choice for two, UKM2 and UKM4. The European Journal of Operational Research is the first choice for two, UKM1 and UKM3, and is also named as a fallback by UKM2 and UKM4. Sending two papers from the same sole author to the same editor within a short window invites exactly the kind of scrutiny, is this one finding sliced into several papers, that the papers do not deserve, since each targets a genuinely distinct question. Staggering is about managing an editor's first impression, not about the science.

Wave 1, send now. UKM2 (International Journal of Forecasting) and UK01a (Data and Policy). These are the two most defensible papers in the pack on a first read: UKM2 is a released, positive, benchmark contribution with a clean three referee history and no unresolved gaps, and UK01a is a sharp, fully self-contained measurement paper at a venue chosen specifically because it fits, after two earlier retargetings taught the programme that an energy venue was the wrong fit. Neither shares a first choice journal with anything else in this wave, so there is no staggering constraint and no reason to wait.

Wave 2, once wave 1 is in a portal, roughly three to four weeks later. UK02 (Energy Policy, first of the Energy Policy cluster) and UKM1 (European Journal of Operational Research, first of that cluster, once its stale status line is corrected). Both are strong, decisively corrected papers, and sending one paper from each of the two remaining large clusters keeps the pipeline moving without opening two fronts on the same journal at once.

Wave 3, staggered again. UK07 (Energy Economics) and UK08 (Journal of Financial Stability, first of that cluster). UK08 is a rigorous negative result and its cover letter needs to say plainly that the absence of positive information is the finding, not a failed study, or a fast reader at the desk may mistake it for one.

Wave 4. UK11 (Ecological Economics) and UKM3 (European Journal of Operational Research, second of that cluster; fix the missing data availability sentence first) and UKM4 (International Journal of Forecasting, second of that cluster, well staggered behind UKM2 by this point). UKM4's short length relative to every other paper in the pack is worth a final look before this wave; if the candidate judges it thin for this journal's usual empirical register, the fallback venue may in fact be the better first send for a four constraint diagnostic paper.

Wave 5, once the candidate has decided on and, if wanted, arranged an independent read for the four newest papers. UK22 (Energy Policy, second of that cluster) and UK19 (Journal of Financial Stability, second of that cluster). Both are honest, heavily self-corrected papers; UK22 in particular demonstrates real scientific care, tracing three withdrawn claims to a single company's exits, and that honesty is worth preserving intact rather than rushing to submission before it has had one more outside pair of eyes.

Wave 6, last. UK15 (Energy Policy, third and last of that cluster) and UK17 (Journal of Banking and Finance, no clustering constraint of its own, placed here because it is one of the four less mature papers rather than for any journal reason). UK15's cover letter needs the same plain framing as UK08's: the paper's contribution is showing that a commonly used index does not identify what it claims to, and that is worth publishing on its own terms.

This order front-loads the two cleanest, least contested papers, spends the middle of the queue working through the six remaining fully red-teamed papers while respecting every same-journal pairing, and holds the four least production-mature papers for the second half of the year, giving time either to commission an equivalent independent read or to accept the current adversarial-verification-pass evidence as sufficient, a decision that belongs to the candidate alone.

---

## Correction to this document, and the code-deposit blocker (verified 2026-07-22)

Two findings in the first draft of this pack were checked directly and one was overstated.

CORRECTED. The claim that "several manuscripts point to the code repository as the open
pipeline" is not accurate. No manuscript cites the GitHub URL at all: a grep across all
thirteen returns zero references. The pack should not have implied the papers contain a
dead link, and they do not.

STANDS, AND IS A REAL BLOCKER. The repository is confirmed PRIVATE (authenticated check
returns visibility PRIVATE; unauthenticated fetch returns HTTP 404). Four manuscripts
nevertheless PROMISE a release in their own text, which is a commitment that must be
honoured at or before publication rather than a false statement today:
  UK-2   supplier failure
  UK-M2  CreditShift, whose entire contribution is a released build recipe
  UK-M4  releases the multistate panel build recipe
  UK-19  releases the pipeline
UK-M2 is the acute case, because a benchmark paper whose contribution IS the artefact
cannot be reviewed, let alone published, without the artefact being reachable. Resolve by
either making the repository public or minting a versioned Zenodo or OSF deposit and
citing its DOI in each of the four papers. Note the licence position is unaffected: the
Freddie Mac papers release recipes and code, never rows, so a public deposit creates no
redistribution problem.

ALSO OUTSTANDING. UK-11's data-availability section promises an archival DOI "will be
minted at submission"; that DOI does not yet exist and the sentence is a promise the
candidate must keep at submission.

FIXED SINCE THE PACK WAS WRITTEN. UK-M1 and UK-M3 carried stale front-matter status lines
reading "G2-real draft" and "G3 draft" although both are G5 complete; both now state G5
with the red team and reference verification recorded. UK-M3 lacked the Freddie Mac
no-redistribution sentence that UK-M1, UK-M2 and UK-M4 all carry in text; it has been
added to its data section.

REMAINING PRODUCTION GAP, honestly stated. UK-19, UK-17, UK-22 and UK-15 have been through
an adversarial verifier and two referees each, and their findings were implemented with
nineteen claims withdrawn, but they do not yet carry the response-to-reviewers documents
and visual abstracts that the other nine have. They are one production artefact behind, not
one review round behind. The reviews happened and are recorded in the workflow record and
in each paper's RESULTS.md; the candidate-facing documents have not been written.

## Five more papers ready (23 July 2026)

UK-16, UK-18, UK-20, UK-26 and UK-29 have completed the same G5 red-team pass as the rest
of this pack (adversarial verification plus implementation of every correction it forced,
reference verification, docx regeneration) and now carry every production artefact the
first nine papers carry: manuscript/UK{n}.docx, figures/visual_abstract.png and
manuscript/response-to-reviewers.md, each on file in the paper's own workspace and copied
into 06-papers-by-status/Completed Papers/. Twenty-nine claims were withdrawn across the
five at this pass (UK-16: 8; UK-18: 6; UK-20: 2; UK-26: 8; UK-29: 5), each listed by name in
its own response-to-reviewers.md rather than left to be inferred from a diff. As with the
four papers above, none of these five has had an independent adversarial read from outside
the pipeline that built it; the same standing question about commissioning one applies here
too.

UK-16, arrears without possessions. Target Journal of Financial Stability (ladder: then
Journal of Banking and Finance, then International Journal of Forecasting for a
possession-flow forecasting variant). One honest caveat: the fully attacked, least
favourable compression factor is 1.22, barely above one, so the paper's real contribution is
the regulated-book compression finding, not the larger 2.53 aggregate headline, and the
non-regulated book's below-parity single-year readings cannot be distinguished from a
court-backlog discharge artefact.

UK-18, who pulls the trigger. Target Journal of Financial Stability (submission ladder: then
Journal of Banking and Finance, then Journal of Corporate Finance; note this reverses the
ordering given for UK-18 in 06-papers-by-status/STATUS.md and in 00-strategy/PROGRAMME-REPORT.md
Section 2, both of which name Journal of Corporate Finance first, see the contradiction note
below). One honest caveat: the least favourable admissible interval for HMRC's
petitioning-creditor share straddles 50 per cent, 44.6 to 55.9, so no majority is claimed, and
the census covers advertised petitions only, since pre-advertisement settlements are
creditor-correlated and structurally excluded from the public record.

UK-20, compensation on the ground. Target Ecological Economics (ladder: then Land Use Policy,
then Global Environmental Change, then People and Nature; note this differs substantially from
the ladder given for UK-20 in STATUS.md and PROGRAMME-REPORT.md Section 2, which name Nature
Sustainability first and do not mention Ecological Economics as the target at all, see the
contradiction note below). One honest caveat: the recovered spatial-risk multiplier is reported
as an interval, 0.834 to 0.906, not a point, and the over-delivery magnitude collapses to an
assumption-free floor of about 9 per cent once the withdrawn 14.2 per cent hard floor claim is
properly bounded.

UK-26, stretching the chain. Target Journal of Financial Stability (ladder: then British
Accounting Review, then International Review of Financial Analysis; note this differs from the
ladder given for UK-26 in STATUS.md and PROGRAMME-REPORT.md Section 2, which name Journal of
Banking and Finance first and Journal of Corporate Finance second, neither of which appears in
the manuscript's own stated ladder, see the contradiction note below). One honest caveat: the
primary finding is a null, no disclosed deterioration signal survives at 0.545 against one
half, and the surviving contribution is that non-filing itself is the informative margin; the
secondary late-share metric's baseline-matched cut, 0.636, leaves masked deterioration on that
metric an open question rather than a closed one.

UK-29, complained out of existence. Target Journal of Banking and Finance (ladder: then
International Review of Financial Analysis, then Journal of Financial Stability). One honest
caveat: the headline odds ratio of 6.50 weakens to 3.12 under the least favourable
pre-specified timing cut, whose interval's lower bound, 1.65, sits below the design's own
11-event minimum detectable ratio of 2.33, and only the narrower claims-management-company PPI
channel was tested and excluded, not the broader contamination channel.

Contradiction note, disk versus the existing status documents. Three of the five manuscripts
state a target-journal ladder in their own front matter that does not match the ladder already
on record in 06-papers-by-status/STATUS.md and 00-strategy/PROGRAMME-REPORT.md Section 2 (no
row for any of these five papers exists in this document's own Section 1 master table, so the
comparison is against those two other documents, not against this one): UK-18's manuscript puts
Journal of Financial Stability first and Journal of Corporate Finance last, the reverse of the
existing record; UK-26's manuscript names Journal of Financial Stability first and British
Accounting Review second, where the existing record names Journal of Banking and Finance and
Journal of Corporate Finance, neither of which the manuscript mentions; and UK-20's manuscript
names Ecological Economics as the target itself, with Land Use Policy, Global Environmental
Change and People and Nature as the ladder, where the existing record names Nature
Sustainability first and does not mention Ecological Economics or People and Nature at all.
This document's own stated rule is that a workspace wins where this document and a workspace
disagree, so the ladders given above for these three papers follow the manuscripts; STATUS.md
and PROGRAMME-REPORT.md have not been changed to match beyond their status column, since a
prose or ladder rewrite there was out of scope for this update, and the candidate should
reconcile the three documents before relying on any one of them for the actual submission
ladder.
