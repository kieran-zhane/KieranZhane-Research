# Cover letter

[EDITOR NAME PLACEHOLDER], Editor
International Journal of Forecasting

Dear [EDITOR NAME PLACEHOLDER],

Please find enclosed my manuscript, CreditShift: A Released Multi Crisis Benchmark for Default Prediction Robustness Under Regime Change, submitted for consideration as a research article in the International Journal of Forecasting.

Credit risk forecasting has, to date, had no released, versioned benchmark for evaluating model robustness across macroeconomic regime change, the kind of shared artefact that fields such as computer vision and general tabular learning already have. CreditShift fills that gap: a deterministic split rule, a five model baseline zoo, and a standardised decay suite, built on the Freddie Mac Single Family Loan Level Dataset and shipped as a licence compliant build recipe rather than as data, since the underlying licence forbids redistributing loan rows. On real data, default class conformal coverage decays in every out of time cell of the model, regime and alpha lattice, a seventeen point loss at the financial crisis deepening to near collapse, as low as 0.03 at the 0.90 level, in the more distant regimes, precisely where discrimination barely moves and where accuracy or marginal coverage reassures a monitor in all but one of the eighty computed cells; a placebo displacement wholly inside the calm training era matches the smallest of these losses, so the suite measures out of time reliability decay at the regime boundaries without attributing it to them. Calibration decay and coverage decay are shown to be distinct failures requiring distinct repairs, and a reference ranking places three boosted tree models in one robust cluster ahead of a logistic scorecard and a multilayer perceptron, though no model tested is robust in absolute terms and the cluster margin at its worst regime subset lies inside sampling error.

The International Journal of Forecasting is the right venue because the paper's core contribution is a forecasting robustness benchmark and evaluation protocol, not a single model result, matching this journal's established interest in benchmarking and evaluation methodology for forecasting under distributional change.

The paper does not claim to release a shared dataset in the usual sense, and does not claim a single best model. Because the underlying data licence forbids redistribution, CreditShift provides a common rule of construction rather than common bytes, a weaker but licence clean form of the shared benchmark guarantee, stated as such throughout; and the leading model group is reported as a statistically indistinguishable cluster, not a single winner, after the red team that reviewed this paper found the ordering within that cluster was not seed stable.

This work is original, sole authored, is not under consideration at any other journal, and uses public loan level mortgage data under a licence permitting publication of aggregate, derived results while prohibiting redistribution of rows; the released artefact accordingly contains code and rules only, never data.

Yours sincerely,

Kieran Zhane
Independent Author
kieranzhane@gmail.com
