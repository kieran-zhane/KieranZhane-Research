# Cover letter

[EDITOR NAME PLACEHOLDER], Editor
Journal of Forecasting

Dear [EDITOR NAME PLACEHOLDER],

Please find enclosed my manuscript, What a Multistate Mortgage Model Can Learn from Public Loan Level Data, and What It Cannot: Instrument Change, Degenerate Support and Estimator-Dependent Discrimination, submitted for consideration as a research article in the Journal of Forecasting.

Multistate and competing risk models of mortgage performance are increasingly estimated on the public Freddie Mac Single Family Loan Level Dataset and evaluated out of time across the financial crisis, the pandemic and the 2022 rate shock, and the appeal of doing so is obvious: the data are free, the panel is long, and the window spans exactly the episodes a study of forecast reliability under changing conditions would want. This paper asks what such an exercise can actually establish on this data and reports four constraints that bound the inference, none of them widely appreciated in the literature that uses this panel: the fields defining the forbearance and modification state are not populated before 2014 and 2016, confirmed by a scan of all 2,800,558,227 loan months of the raw files, so claims about that state spanning the financial crisis are partly claims about when the data began recording it; the state's support is exactly degenerate in the calibration era and nearly so in the pre-2014 population, where the longest spell under the only recorded trigger is two months, carried by 35 loans; discrimination on the rarer loss relevant transitions is estimator dependent, three model families disagreeing by 0.26 of area under the curve on identical rows; and transition specific miscalibration already exists in a held out in distribution control, with the sign of its out of regime change on the loss relevant transition depending on the metric's scale. Against these constraints, one positive result survives in every one of the eighteen family by regime cells of the paper's own derived grid: the high volume transition from current to early delinquency discriminates at 0.743 to 0.872 on the full cells, minimum in the boosted family in the pandemic window and maximum in the neural family in the post-crisis window, with a calibration drift against the control of 0.0008 for the best family against 0.0094 for the linear one, stated as stability under the design's joint calendar and vintage displacement.

The Journal of Forecasting is the right venue because the contribution is about forecast evaluation practice: what out of time discrimination and calibration statistics on this widely used public panel can and cannot support, a set of four cheap pre-evaluation diagnostics, and a documented reliability envelope for the one transition the panel forecasts well, all of direct use to forecasting studies that will use this dataset after it.

The paper is deliberately explicit about its own corrections, because they are the evidence for the diagnostics it recommends. An earlier version claimed that pooled model calibration passes while transition specific calibration on the forbearance exit fails by a factor of sixteen; that claim was withdrawn after an adversarial review found the underlying state definition was substantially a recording artefact, and it now appears only in an appendix documenting why it failed. A later adversarial rerun then corrected the reframed paper's own positive claim: a published discrimination range of 0.745 to 0.843, quantified over eighteen cells, was in fact the extreme of the ten cells then printed and is withdrawn in favour of the full grid envelope now reported, with the winning cells named and the evaluation support stated. Both corrections, and the protocol that produced them, are in the manuscript.

This work is original, sole authored, is not under consideration at any other journal, and uses public loan level mortgage data under a licence permitting publication of aggregate, derived results while prohibiting redistribution of rows; only a code recipe that rebuilds the panel from a reader's own licensed download is released.

Yours sincerely,

Kieran Zhane
Independent Author
kieranzhane@gmail.com
