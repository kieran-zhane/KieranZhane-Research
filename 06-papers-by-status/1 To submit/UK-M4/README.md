# UK-M4. What a Multistate Mortgage Model Can Learn from Public Loan-Level Data, and What It Cannot

Target journal: International Journal of Forecasting (fallback European Journal of
Operational Research).

Headline as it stands after two rounds of hostile re-analysis: four constraints bound what
any multistate model estimated on the public Freddie Mac panel can establish. The fields
defining the forbearance state are unpopulated before 2014 and 2016, so composition claims
spanning the financial crisis are partly recording claims. The state's calibration-era
support is degenerate, every spell lasting exactly one month in every year before 2014, so
out-of-time evaluation there is extrapolation. Discrimination on the rare loss-relevant
transitions is a property of the estimator rather than the data, three families spanning
0.49 to 0.76 in area under the curve on identical rows. Conditional calibration already
fails in a held-out in-distribution control and improves out of regime on the credit-event
transition. One narrow positive result: the current-to-early-delinquency transition
discriminates at 0.745 to 0.843 for every family in every regime. The paper's original
organising claim was retracted twice and both retractions are reported in its appendices.

Source of truth: 05-paper-workspaces/UKM4-mortgage-multistate/

---

**Note added 8 August 2026 (revision programme batch 2, record keeper pass).** The paragraph above predates batch 2 of the structured revision programme (`00-strategy/REVISION-PROGRESS.md`) and is left in place as the original record rather than rewritten. Two things it says are now superseded.

Target journal is the Journal of Forecasting, not the International Journal of Forecasting named above; confirmed directly against the cover letter in the workspace. These are two distinct journals, so the difference is not cosmetic.

The abstract's one positive result, discrimination of 0.745 to 0.843 "for every family across every regime", is corrected. That range is the extreme of only the 10 cells the manuscript's tables printed, not of the full 18-cell family by regime by transition space the sentence asserts (all 18 evaluated, 0 skipped). The true full-cell envelope is [0.74344, 0.87210]: the upper endpoint fails by plus 0.029, and cells Table 4 omitted exceed the published ceiling decisively; the lower endpoint fails at three decimal places in the very cell that produced the published 0.745, an artefact of an undisclosed reservoir subsample, though its confidence interval brackets 0.745 so that violation is marginal rather than decisive. Honestly in the paper's favour, all 18 cells sit at or above 0.743, so the qualitative claim survives even though the published numeric range does not.

Gate green, 8 of 8 checks. Full detail, including the shared-backbone placebo finding across all four M-series papers, is in `00-strategy/REVISION-PROGRESS.md`.
