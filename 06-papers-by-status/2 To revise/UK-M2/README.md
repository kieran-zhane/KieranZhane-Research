# UK-M2: CreditShift

Full title: CreditShift: A Released Multi-Crisis Benchmark for Default-Prediction Robustness Under Regime Change
Target journal: International Journal of Forecasting (released alongside the CreditShift build recipe)
Status: submission-ready, G5 complete, three referees, revised

This is the first released, versioned, multi-crisis regime out-of-distribution benchmark for credit default; credit has had no WILDS or TableShift analogue, TableShift's one credit task being a single non-temporal split. Because the underlying Freddie Mac licence forbids redistributing rows, the benchmark ships as a licence-compliant build recipe, a deterministic split rule plus a baseline zoo plus a decay suite, that reproduces byte-identically from a licensed download. Class-conditional default-class coverage decays across every regime boundary for all five baseline models tested (logistic regression, gradient-boosted machine, multilayer perceptron, XGBoost, LightGBM) while marginal coverage rises, often where the area under the curve barely moves. Calibration decay and coverage decay are distinct failures needing distinct repairs: recalibration fixes expected calibration error but, under a stale conformal threshold, wrecks the prediction sets, while a conformal re-fit fixes coverage but not calibration, and only both together fix both. A robustness-aware leaderboard places the three boosted-tree models in one cluster ahead of logistic regression and the multilayer perceptron, though no model is robust in absolute terms.

This folder holds copies only. The workspace at [`05-paper-workspaces/UKM2-creditshift-benchmark/`](../../../05-paper-workspaces/UKM2-creditshift-benchmark/) is the source of truth for the pipeline, data, code, and full manuscript history.
