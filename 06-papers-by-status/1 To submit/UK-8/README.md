# UK-8: Validating the Bank of England's CBES sectoral rankings against realised insolvencies

Target journal: Journal of Financial Stability (ladder: then Energy Economics, then Climate Policy)
Status: submission-ready, G5 complete

This is the first backtest of a supervisory climate stress test's credit-loss projections against realised outcomes. Digitisation of the only available chart, since no machine-readable CBES data exists, is shown mathematically safe under Monte Carlo perturbation, and the sector mapping survives all 36 defensible alternative Standard Industrial Classification groupings without flipping sign. But the headline "robust inversion" claim, which the supervisor had ratified after the first round, does not survive sector-specific pre-trend counterfactuals: under the paper's own fourth baseline convention, the correlation flips from minus 0.32 to plus 0.14. The paper was rebuilt around a validation-protocol contribution with a genuinely negative result, namely that CBES's Late Action ranking was not positively informative and no point estimate is significant, rather than around a robust inversion that did not hold up.

This folder holds copies only. The workspace at [`05-paper-workspaces/UK08-scenario-backtest/`](../../../05-paper-workspaces/UK08-scenario-backtest/) is the source of truth for the pipeline, data, code, and full manuscript history.

---

**Note added 7 August 2026 (revision programme batch 1, record keeper pass).** The paragraph above predates batch 1 of the structured revision programme (`00-strategy/REVISION-PROGRESS.md`) and is left in place as the original record rather than rewritten. The target journal it states is now superseded, and the headline needs a precision caveat the paragraph above does not carry.

Target journal is the Journal of Banking Regulation, not the Journal of Financial Stability named above; confirmed directly against the cover letter in the workspace.

The adjudication's promoted headline number does not survive at the paper's own stated precision. The calendar-matched No Additional Action arm's plus 0.214 rests on Chart 4.4 bar-height gaps of 1 and 2 native raster pixels, below both the stated 0.5 percentage point precision and the 0.2 percentage point cross-digitisation agreement, so at the paper's true precision only the sign of that arm is defensible. The Late Action side of the adjudicated replacement sentence is precision-invariant and stands unchanged (minus 0.321 pooled, plus 1.000 within class, minus 0.368 placebo). Separately, the abstract's envelope claim of [-0.71, -0.04] is corrected: the true envelope over the derived 24,840-cell space is [-1.00, +0.94].

Gate green, 8 of 8 checks. User-side blockers still stand before an actual portal submission: a data request to the Bank of England for the Chart 4.4 values, watchlist-use citations, and a Zenodo DOI at submission. Full detail in `00-strategy/REVISION-PROGRESS.md`.
