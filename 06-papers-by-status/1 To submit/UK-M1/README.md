# UK-M1: Marginal coverage is not reliability

Full title: Marginal Coverage Is Not Reliability: Class-Conditional Conformal Default Prediction Across Macroeconomic Regimes
Target journal: European Journal of Operational Research
Status: submission-ready, G5 complete, three referees, revised

Split-conformal probability-of-default sets calibrated on a calm pre-crisis era keep their marginal coverage, and even over-cover after a shock (0.90 rising to 0.99 across the 2008, post-crisis, COVID and 2022 regimes), but this is an artefact of a one to seven per cent base rate: the sets attain coverage by predicting non-default while default-class coverage is essentially zero. Under a per-class threshold, coverage holds at nominal in-calibration and collapses across every regime boundary, in both macroeconomic directions, by 14 to 45 points. The mechanism claim was corrected by a red-team-demanded experiment: the earlier draft called the collapse concept shift, but running weighted conformal on the defaulter class recovers default-class coverage and matches in-regime recalibration, showing the collapse is instead a covariate shift in the defaulters' own feature distribution, since crisis defaulters are prime-looking loans unlike pre-crisis defaulters. Repair is in-regime recalibration on a small sample of realised defaults, and group-conditional calibration equalises default-class coverage across credit-score bands. Built on the full Freddie Mac Single-Family Loan-Level Dataset, 48.6 million loans across 107 origination quarters and six vintage regimes, the strongest-grounded empirical backbone in the programme.

This folder holds copies only. The workspace at [`05-paper-workspaces/UKM1-conformal-credit/`](../../../05-paper-workspaces/UKM1-conformal-credit/) is the source of truth for the pipeline, data, code, and full manuscript history.

---

**Note added 7 August 2026 (revision programme batch 1, record keeper pass).** The paragraph above predates batch 1 of the structured revision programme (`00-strategy/REVISION-PROGRESS.md`) and is left in place as the original record rather than rewritten. Two things it says are now superseded.

Target journal is the Journal of the Operational Research Society, not the European Journal of Operational Research named above; confirmed directly against the cover letter in the workspace.

The framing has also moved. A within-regime placebo, a two to three year vintage displacement placed wholly inside the calm pre-crisis era with zero label events in the crisis calendar, reproduces 71 per cent of the paper's own smallest printed boundary collapse (default-class coverage falls 10.6 points at alpha 0.1 while AUC stays flat). A genuine crisis-specific component survives on top of that drift, so the paper is reframed rather than withdrawn: from "collapse across macroeconomic regime boundaries" to "out-of-time vintage displacement that regime shifts deepen". The current manuscript and cover letter already carry this framing, and the mechanical submission gate passed 8 of 8 checks against them. Full detail, including the implication for UK-M2, UK-M3 and UK-M4, is in `00-strategy/REVISION-PROGRESS.md`.
