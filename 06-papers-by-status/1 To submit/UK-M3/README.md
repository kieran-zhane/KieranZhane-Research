# UK-M3: Explanations a supervisor can test

Full title: Explanations a Supervisor Can Test: A Regulator-Aligned Evaluation Battery for Machine-Learning Credit Models
Target journal: European Journal of Operational Research
Status: submission-ready, G5 complete, three referees, revised

This paper is a pre-specified explainability evaluation battery, covering cross-method disagreement, stability, monotonicity, recourse validity and robustness, mapped to verbatim, page-anchored European Banking Authority and European Central Bank supervisory clauses. The central finding, computed on a real pre-financial-crisis to financial-crisis regime retrain rather than a within-dataset stub, is that adverse-action recourse computed under the pre-crisis model survives a within-regime bootstrap retrain 83 to 94 per cent of the time but a real crisis regime retrain only 51 to 66 per cent of the time (the linear scorecard falling from 0.943 to 0.514); a threshold-neutralised variant with a matched reject rate retains the effect, explanation stability drops, and the top adverse-action driver flips from credit score to interest rate. The per-instance signal is clean for the linear scorecard, around 18 standard deviations above the bootstrap baseline, but noise-dominated for the gradient-boosted machine and multilayer perceptron models, around 2 to 6 standard deviations, and this is reported honestly rather than smoothed over. Built on the full Freddie Mac Single-Family Loan-Level Dataset, the same empirical backbone as UK-M1 and UK-M2.

This folder holds copies only. The workspace at [`05-paper-workspaces/UKM3-xai-battery/`](../../../05-paper-workspaces/UKM3-xai-battery/) is the source of truth for the pipeline, data, code, and full manuscript history.

---

**Note added 8 August 2026 (revision programme batch 2, record keeper pass).** The paragraph above predates batch 2 of the structured revision programme (`00-strategy/REVISION-PROGRESS.md`) and is left in place as the original record rather than rewritten. The target journal it states is now superseded.

Target journal is Decision Support Systems, not the European Journal of Operational Research named above; confirmed directly against the cover letter in the workspace.

An envelope check over the released code's own 24-cell product (model by tau-rule by action-cap by B, reproduced to nine decimal places) finds the abstract's matched-collapse claim of "0.125 to 0.253" fails at both ends: the true matched envelope is [0.097074, 0.261905]. The true full-space minimum, 0.097074, sits 23 per cent below the published floor. The published maximum, 0.429422, is the true maximum, the first published endpoint in the programme to coincide with the true extreme. All 24 cells carry a positive drop, so the sign survives space-wide even though the published floor does not.

Gate green, 8 of 8 checks, 0 findings. Full detail, including the shared-backbone placebo finding across all four M-series papers, is in `00-strategy/REVISION-PROGRESS.md`.
