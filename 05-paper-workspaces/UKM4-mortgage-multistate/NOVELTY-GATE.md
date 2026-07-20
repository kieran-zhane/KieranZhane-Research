# UK-M4 novelty gate (run 2026-07-20, F5 agent) — verdict: NARROWING (rapidly)

The field is mature and converging on this territory from three directions (the Edinburgh
multistate-econometrics school, the Lessmann-group multistate-ML line, and the Sigrist
spatial-ML-calibration line). The paper survives only as the CONJUNCTION below; every
single axis alone is already published. Re-run this scan before submission.

## The five nearest neighbours (cite and differentiate all of them in the intro)
1. Medina-Olivares, Xia, Lessmann & Klein (2026), arXiv:2603.26309 [preprint] — semi-
   structured multi-state DELINQUENCY model on public Freddie SFLLD with transition-
   conditional ECE. CLOSE, the most dangerous. But: 4-state delinquency ladder only (NO
   prepay / modification / foreclosure exits); 2016-2022 window (no GFC, no rate shock);
   geography a covariate; single benchmark; no artefact.
2. Kündig & Sigrist (2026), EJOR in press (arXiv:2410.02846) — tree-boosting + spatio-
   temporal Gaussian-process frailty on public Freddie 1999-2022, expanding-window OOT,
   ECE, portfolio loss distributions. CLOSE on spatial + OOT + loss. But: BINARY 90+dpd
   default only, no states; ends 2022; pooled calibration only.
3. Sirignano, Sadhwani & Giesecke (2021), J. Financial Econometrics 19(2), 313-368 — deep
   multi-period transition model, 120M+ loans. CLOSE methodologically. But: PROPRIETARY
   CoreLogic data ending 2014; discrimination-led evaluation; no artefact.
4. Bocchio, Crook & Andreeva (2023), IJF 39(4), 1655-1677 — dynamic multi-state mortgage
   delinquency with recurrent events for stress testing (+ Djeundje, Crook & Andreeva 2025,
   EJOR 327(2), 703-715, multistate portfolio profitability). CLOSE on framework, in the
   first-choice journal. But: scenario orientation, no ML comparison, no regime-wise
   transition-specific calibration audit, no spatial, no artefact.
5. Blumenstock, Lessmann & Seow (2022), JORS 73(1), 26-38 — DeepHit/RSF vs Cox/Fine-Gray
   for default+prepay competing risks on US mortgages. MODERATE: two terminal risks only,
   discrimination-led.
Also: Mushava & Murray (2024), Data in Brief 54, 110262 — a released public Freddie
benchmark, but BINARY and cross-sectional (the artefact claim must be positioned against
this, narrowly); Austin et al. (2022, Diagn & Progn Research 6:2) and Alberge et al.
(arXiv:2602.00194) — the biostat competing-risk calibration machinery (ICI, CR
D-calibration) NOT yet applied to mortgage multistate models across regimes.

## Already settled (never claim these)
Joint competing-risk prepay/default hazards (Deng-Quigley-Van Order 2000 lineage); cure/
resolution episodes (Ambrose & Capone 1998/2000) and modification-vs-self-cure redefault
(Calem, Jagtiani & Maingi 2021; corrected from the mis-attributed An et al. by S5
reference verification); multistate mortgage stress frameworks (Bocchio 2023, Djeundje 2025);
"ML beats econometrics" (Sirignano 2021, Blumenstock 2022); spatial frailty/contagion
(Babii-Chen-Ghysels 2019, Calabrese & Crook 2020, now + ML + loss in Kündig-Sigrist).

## The defensible delta (the conjunction, and the abstract's organising claim)
On public Freddie SFLLD spanning 1999-2025: a FULL-EXIT multistate loan-month panel
(current / delinquent / cure / modification-forbearance / prepay / foreclosure-REO; every
neighbour truncates this space) x a THREE-FAMILY comparison (discrete-time multinomial
hazard vs gradient boosting vs deep survival) x the headline lens nobody uses:
TRANSITION-SPECIFIC CALIBRATION EVALUATED REGIME-BY-REGIME across GFC, COVID-forbearance
and the 2022-24 RATE SHOCK (untouched by all neighbours, whose windows end by 2022), with
portfolio-level loss tying calibration failure to economic cost, and a released
leakage-free multistate panel RECIPE as the artefact (narrowly vs Mushava-Murray).

## Mandatory repositioning (all applied to SPEC)
1. No "first multistate mortgage model" / "first ML-vs-econometrics on Freddie" / "first
   calibration on Freddie" claims — each individually taken.
2. Spatial DEMOTED from headline to controlled component: the open question is whether
   regional dependence survives in a multistate setting and matters for transition-
   specific calibration, not a spatial-methods contribution.
3. The evaluation MUST genuinely include the 2022-24 rate-shock regime (our monthly
   performance runs to 2025Q3 — the decisive data advantage over every neighbour).
4. Modification/forbearance must be a REAL state with real volume (Stage-0 verifies), the
   strongest differentiator vs Medina-Olivares.
5. Frame the calibration lens as the multistate generalisation of the programme's
   class-conditional coverage claim; import the biostat CR-calibration metrics (ICI,
   graphical calibration, CR D-calibration) as named machinery.
6. Cite Medina-Olivares and Kündig-Sigrist explicitly in the introduction; re-run the
   novelty scan at submission (the Lessmann group is one revision from adding exit states).
