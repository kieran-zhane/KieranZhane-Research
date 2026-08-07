# Cover letter

[EDITOR NAME PLACEHOLDER], Editor
Journal of the Operational Research Society

Dear [EDITOR NAME PLACEHOLDER],

Please find enclosed my manuscript, Marginal Coverage Is Not Reliability: Default-Class Conformal Coverage Under Vintage Displacement and Regime Shift, submitted for consideration as a research article in the Journal of the Operational Research Society.

The paper studies conformal prediction sets for probability of default on a stratified sample of the Freddie Mac Single-Family Loan-Level Dataset, evaluated out of time across the 2008 financial crisis, the post-crisis period, the COVID-19 pandemic and the 2022 rate shock. The central finding is a trap in the statistic a model-risk function would naturally compute: marginal coverage stays high, and often over-covers, reaching 0.99 after shocks, while default-class coverage, the object a credit decision actually depends on, falls below nominal in every out-of-time cell of the paper's full specification space, with per-cell gaps at the 0.90 target ranging from 5.7 points (seed 7, 60 months, crisis, APS) to 74.0 points (seed 2, 36 months, the forbearance-confounded COVID-19 cell, LAC) and seed-mean gaps from 11.6 to 50.9 points. A within-regime placebo relocates the cause: a two-to-three-year vintage displacement wholly inside the calm pre-crisis era, with no crisis-calendar event in any label window, reproduces the collapse signature, coverage falling 10.6 points while AUC stays flat, so the driver is ordinary out-of-time displacement, which regime shifts deepen rather than create. Two repairs, reweighting the defaulter calibration and a small in-regime recalibration, restore default-class coverage at realistic data budgets, and the same machinery equalises default-class coverage across credit-score bands, a result certified against a permutation null.

The Journal of the Operational Research Society is the right venue because the contribution is a decision-relevant reliability diagnostic for an operational risk model in live use across the OR practice community: a gap between the headline statistical guarantee a validation team reports and the guarantee a decision maker actually needs, together with the monitoring prescription that follows from the placebo, namely that class-conditional coverage must be tracked continuously as a function of time out of calibration rather than re-examined only when a visible macroeconomic break arrives.

The paper is deliberately conservative about what it does not establish. It does not claim that conformal prediction is unreliable in general. It does not claim to identify the mechanism of the within-defaulter change: an identification proposed in an earlier version was withdrawn after reverification showed the design has only a positive arm, and both repairs draw on the same in-regime information as ordinary recalibration. The COVID-19 cell is flagged as confounded by forbearance policy and as the least seed-stable cell in the space, and no conclusion rests on it. A conformalised lifetime-PD survival extension fails for the rare default event and is reported as an open limitation rather than folded into a robustness appendix.

This work is original, sole-authored, is not under consideration at any other journal, and uses public loan-level mortgage performance data under a licence that permits publication of aggregate, derived results while prohibiting redistribution of the underlying rows; no row of that data is reproduced anywhere in the manuscript or its supporting material.

Yours sincerely,

Kieran Zhane
Independent Author
kieranzhane@gmail.com
