# Cover letter

Kieran Zhane
Independent Author
kieranzhane@gmail.com

To the Editors, Journal of Financial Stability

Dear Editors,

I am submitting "Did the Warnings Warn? An Outcome Backtest of the ESRB's Residential Real Estate Acts, and the Specification Space It Cannot Escape" for consideration as a full-length research article.

Between 2016 and 2021 the European Systemic Risk Board issued 26 dated, country-specific legal acts on residential real estate vulnerabilities across 18 countries, every one of them before the 2022 tightening. That is a complete, public, dated ranking of European housing-credit risk produced by the institution charged with producing it, and it has never been confronted with the outcome record it was meant to anticipate. The Board's own follow-up machinery assesses whether national authorities responded appropriately; it does not ask whether the underlying assessment was borne out.

The paper does that confrontation and reports what it can and cannot settle. Three claims survive attacks that could have failed. The parsed register is exact: 26 acts, three cohorts, 18 warned countries against 13 unwarned European controls, with zero discrepancies against the published index under a construction that deletes acts, rewrites titles and substitutes country names. On a constant-composition panel of banks reporting at both endpoints, warned countries' internal-ratings-based residential defaulted share moved 0.895 percentage points worse than controls over 2021Q4 to 2025Q2, with a label-permutation p of 0.00908, while the independent Eurostat arrears system shows 0.579 percentage points at a p of 0.10179. And the design recovers an injected warned-country effect of 0.58 percentage points 81.5 per cent of the time at a realised size of 0.072.

What the paper reports in place of a headline is a bound, and this is the contribution I would most like a referee to test. An earlier draft carried a conditioned null of -0.02 percentage points and defended it as informative. Deriving the specification space from the analysis code by inspection rather than declaring it, and evaluating the coefficient on every admissible cell, the same coefficient runs from -0.9235 to +5.0839 percentage points across 23,744 evaluable specifications, with a permutation p below 0.02 at both ends and opposite signs. Holding the measurement window at the published values and varying only what the earlier draft varied, the range across those 247 cells is still -0.5962 to +1.5519. The reason is instructive and general: the base quarter, the end quarter and the pre-window quarter were fixed as module-level constants that no robustness cut ever touched, so a one-at-a-time robustness section could not see them. That star reaches 0.52 per cent of the space.

I think this is a paper for the Journal of Financial Stability rather than for a forecasting or a methods outlet, because the object is an institution's issued acts and the audience is the people who write and evaluate them. But the methodological half travels: any backtest whose robustness section moves one knob at a time is exposed to the same failure, and the repair costs minutes of compute.

Two further things a referee should know at the outset. Four of the eight attacks registered against this paper's own claims proved unable to return a pass on a construction where the claim is true, and are reported as inadmissible with the computation that explains each failure rather than quietly dropped. And one registered attack, on whether the conditioning leaks hindsight through current-vintage indicator series, is not implementable on the published documents: recovery of as-of-vintage country values from the December 2021 risk dashboard yields 1 of 24 countries for household debt and 0 of 24 for residential property price growth, so the claim it would have tested is dropped and vintage leakage is stated as an untestable limitation.

All data are open and were retrieved by direct download with no registration or account of any kind. The full pipeline is deterministic at a fixed seed, was re-run end to end after completion with every results file reproducing byte-identically, and every raw input file's sha256 digest matches the project manifest.

The manuscript is not under consideration elsewhere, has no co-authors, and reports no funding or competing interests. I have no institutional affiliation.

Thank you for considering it.

Yours faithfully,

Kieran Zhane
