# Cover letter

[EDITOR NAME PLACEHOLDER], Editor-in-Chief
Decision Support Systems

Dear [EDITOR NAME PLACEHOLDER],

Please find enclosed my manuscript, Explanations a Supervisor Can Test: A Regulator-Aligned Evaluation Battery for Machine-Learning Credit Models, submitted for consideration as a research article in Decision Support Systems.

European banking supervisors expect machine-learning credit models to be explainable, stable, economically plausible and actionable, but state these expectations as principles rather than as tests a validation function could run. The paper codifies four such expectations, cross-method disagreement on adverse-action reasons, stability of those reasons under retraining, monotonicity consistency with declared economic priors, and recourse validity with its robustness under retraining, into a pre-specified battery mapped to verbatim, paragraph-anchored sentences of the European Banking Authority and European Central Bank supervisory texts, and runs it on the Freddie Mac Single-Family Loan-Level dataset across a dated pre-crisis to crisis retrain boundary.

The empirical result is reported together with the falsification work that disciplines it, and I would rather the editors see that directly. Scorecard recourse survival falls from 0.943 under a within-pre-crisis bootstrap retrain to 0.514 under the crisis-block retrain, and the fall is positive at all 24 cells of the specification space derived programmatically from the released code, from 0.097 at the least-favourable cell to 0.429 at the headline cell, each extreme reported with its winning specification. The paper's placebo then reattributes the effect: ten vintage boundaries lying wholly inside the calm 1999 to 2004 block remove more raw recourse than the crisis boundary in 29 of 30 model-boundary pairs, 0.702 to 0.941 for the scorecard against its 0.429, so recourse invalidation on these data tracks out-of-time vintage displacement, and the paper claims a displacement effect that the crisis boundary instantiates rather than a crisis effect. The decision-support conclusion is sharpened rather than weakened by this reattribution: promised recourse must be re-validated at every model update, not at crisis updates alone, which is where the European Central Bank's update-monitoring expectation already sits.

Decision Support Systems is the right venue because the contribution is an operational evaluation protocol for credit decision systems under regulatory constraint: an auditable battery a model-validation function can run each review cycle, with every metric fixed in code before any result is seen.

The paper does not claim that explainability methods are unreliable in general, does not claim to be the first explainability evaluation for credit, and, having conceded a nearest competitor's prior coverage of counterfactual robustness under retraining, claims only the combination: the four axes as one pre-specified protocol tied to European supervisory text, with recourse robustness carried across a real dated out-of-time boundary and disciplined by a placebo.

This work is original, sole-authored, is not under consideration at any other journal, and uses public loan-level mortgage data under a licence permitting publication of aggregate, derived results while prohibiting redistribution of rows; a secondary, clearly labelled public credit-card dataset is used only to demonstrate the battery's machinery.

Yours sincerely,

Kieran Zhane
Independent Author
kieranzhane@gmail.com
