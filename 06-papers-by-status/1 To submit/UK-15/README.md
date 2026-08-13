# UK-15: Who gets the grant?

Full title: Who Gets the Grant? A Census-Scale Measurement of Heat Pump Diffusion and Subsidy Incidence from 24 Million Energy Certificates
Target journal: Ecological Economics (ladder: then Energy Policy, then Energy Economics)
Status: submission-ready. Docx, visual abstract and response-to-reviewers are on file; one red-team round complete (referees plus an adversarial verification pass that checked 92 claims and forced withdrawal of one claim and correction of several reported figures, with no change to the headline conclusion). The revised manuscript's own title now states plainly what the paper is: a well-powered null, and why an adoption concentration index does not identify subsidy incidence.

This paper is an honest null, not an underpowered one. It measures the distributional incidence of Boiler Upgrade Scheme era heat pump adoption using 23.5 million England and Wales domestic EPC certificates, identifying 69,259 English retrofit heat pump properties in the scheme window (23 May 2022 to 31 March 2026) against 24.85 million households across 32,844 lower super output areas. The statistic named to carry the abstract, the concentration index of adoption by deprivation decile, came back at plus 0.0173, with a 95 per cent bootstrap interval of minus 0.0005 to plus 0.0357. At this sample size the design has 80 per cent power to detect a true concentration index of 0.0255 or larger, so this is a precisely estimated absence of an aggregate deprivation gradient, not a failure to detect one for lack of data. The null is not informative on its own, because it is the sum of two large, opposed components that cancel: owner-occupied adoption is markedly pro-affluent (concentration index plus 0.1235) while social-rented retrofit is markedly pro-deprived (minus 0.1243), and the adoption profile by deprivation decile is a non-monotone inverted U peaking in the middle of the distribution rather than a gradient. The one arm of the headline that was clearly non-zero, the property-value concentration index of plus 0.1596, loses 80 to 90 per cent of its magnitude once mains-gas prevalence and rurality are conditioned on, and loses significance in the simplest specifications, so the property-value gradient in adoption is the gas grid, not wealth. As an internal benchmark computed on the identical data and machinery, the deprivation-targeted ECO obligation scheme reaches minus 0.2484, confirming that the flat-grant null is a real absence of targeting rather than a limitation of the method.

This folder holds copies only. The workspace at [`05-paper-workspaces/UK15-heat-pump-incidence/`](../../../05-paper-workspaces/UK15-heat-pump-incidence/) is the source of truth for the pipeline, data, code, and full manuscript history.

---

**Note added 13 August 2026 (revision programme batch 5, record keeper pass).** The target journal
line above is superseded and was never corrected when UK-15 moved here in batch 3.

Target journal is Energy Policy, not Ecological Economics; confirmed directly against the cover
letter in the workspace, which opens "Please find enclosed my manuscript... submitted for
consideration as a research article in Energy Policy." `00-strategy/REVISION-PROGRESS.md`'s own
batch 3 entry for this paper also carries the stale Ecological Economics reading, sourced there to
"the workspace README card" rather than the cover letter directly, since batch 3 was compiled from
the commit record rather than run as a live verification pass; that entry is corrected alongside this
one. These are two distinct journals, so the difference is not cosmetic.
