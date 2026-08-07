# UK-40: Validating Risk Rating 2.0 against realised flood claims

Full title: Repricing the Flood: does Risk Rating 2.0 predict realised claims?
Axis: Climate
Countries: United States
Target journal: Journal of Financial Stability (ladder: then Journal of Banking and Finance, then Climate Policy; Nature Sustainability reachable only if the distributional result is strong)
Status: Stage-0 running as of 2026-07-23

UK-40 asks the question the large take-up-and-affordability literature on FEMA's Risk Rating 2.0 has not asked: did the repricing of 4.7 million National Flood Insurance Program policies onto property-level modelled risk actually track realised claims. Using the open OpenFEMA redacted claims and policies registers, it exploits the phase-in overlap, where legacy-rated and Risk Rating 2.0-rated policies coexist in the same years and places, to test whether the new premium ordering predicts realised 2022 to 2026 claim incidence and severity better than the legacy zone-based ordering, and where in the risk distribution (inland pluvial versus coastal surge) the repricing adds genuine discrimination. A distributional arm checks whether premium-to-realised-loss alignment differs across income and social-vulnerability strata. The pre-specified attack fixes the discrimination-gain statistic against two named confounds: selection into rating regime, since which policies were Risk Rating 2.0-rated during phase-in was not random (new policies first, repriced households selectively lapsing), addressed by comparing within geography-by-cohort cells and modelling the lapse margin explicitly rather than treating it as a nuisance; and event concentration, since 2022 to 2026 losses are dominated by a handful of hurricanes, addressed by a pre-registered leave-one-event-out and cluster-by-event robustness pass, with the headline required to survive deletion of the single largest event or be stated as event-conditional. Claim incidence is rare, so class-conditional evaluation and minimum-detectable-effect reporting apply throughout.

Workspace: [`05-paper-workspaces/UK40-nfip-rr2-validation/`](../../../05-paper-workspaces/UK40-nfip-rr2-validation/).
