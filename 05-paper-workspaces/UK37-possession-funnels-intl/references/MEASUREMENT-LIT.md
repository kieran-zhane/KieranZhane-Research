# UK-37 measurement rebuild: journal fit, precedents, references

Scout note prepared 2026-08-01. Sources checked live this session; verification status recorded
against every reference. Nothing here is drawn from the workspace results except the facts already
adjudicated in `attacks/v2r3_restriction.json`, `RESTRICTION-TEST-REGISTER.md` and
`V2-RESTRICTION-RUN.md`, which are treated as given.

The paper to be placed is a MEASUREMENT paper. Its contribution is a decision procedure: given a
published administrative comparison, a documented perimeter or definitional move inside the window,
and the dispersion the underlying counts actually carry, decide whether the comparison can bear an
interpretive reading at all. UK-37 applies it to the FCA/Bank of England MLAR possessions-per-arrears
series and reaches a determinate verdict of "not decidable at any window", with neither the headline
nor the withdrawal licensed.

---

## TASK ONE. Journal fit

### 1.1 Journal of Official Statistics (JOS)

**What it is.** Quarterly, peer reviewed, open access. Published by SAGE on behalf of Statistics
Sweden, in cooperation with Statistics Norway and Statistics Finland. ISSN 0282-423X (print),
2001-7367 (electronic). Moved from Sciendo to SAGE; the Sciendo era DOIs are `10.2478/jos-YYYY-NNNN`
and the SAGE era DOIs are `10.1177/0282423X...`.

**Scope, as published by SAGE.** JOS publishes research articles on survey methodology and other
aspects of the production of official statistics. Intended readers are researchers and practitioners
in academia, government, business or research organisations. The stated topic list covers
methodologies and policies for collection, processing and analysis of data and for the presentation
and dissemination of statistics, based on traditional surveys, censuses, registers, or new and
emerging types of data source. Named topics include: measurement error; estimation and inference;
analytical uses of data; index methodology; time series analysis; quality aspects of official
statistics production; systems and architectures for statistics production; the role of statistics in
today's society; the relations between producers, users and respondents; and evaluation and
identification of statistical needs.

**Article shape and length.** JOS takes research articles, research notes (explicitly "shorter than
regular articles", held to the same standards but with less strict requirements for completeness and
detail of analysis and presentation), comments on recent articles, other short communications, book
reviews and letters. No stated word limit. The journal does not publish footnotes or endnotes;
subsections are labelled "Subsection X.x"; references sit after appendices. Observed article lengths
in the target genre: Chen et al. (2020) is 14 journal pages; Smith, van den Brakel and Horsfield
(2024) is 35 journal pages. So a 9,000 to 12,000 word full article is well inside the envelope, and
a research note is a live fallback if the paper is trimmed to the diagnostic plus the single
application.

**Is UK-37 in scope?** Yes, squarely, on three independent hooks in the published topic list:
"quality aspects of official statistics production", "time series analysis", and "the relations
between producers, users and respondents". The genre is already established in the journal by
Chen et al. (2020) on coding changes creating jumps in an otherwise continuous trend, and by
Smith, van den Brakel and Horsfield (2024) on estimating discontinuities from an instrument change
in an ONS series. The one caveat: both of those papers estimate and adjust the discontinuity. UK-37
argues that the discontinuity cannot be estimated well enough to license any adjustment. That is a
harder sell to a methods journal, but it is a genuine and citable gap, and it is the paper's actual
contribution.

**Live risk.** JOS is not a Q1 journal. Scimago-derived listing for 2024: best quartile Q3, SJR
0.407, h-index 35, subject category Statistics and Probability (Q3), impact score 1.04. For a
programme whose stated target is Q1 outlets, putting JOS at the top of the ladder means accepting a
Q3 placement for a paper that has already burned two certification rounds. See 1.7.

### 1.2 International Journal of Housing Policy (IJHP)

Taylor and Francis. ISSN 1949-1247 (print), 1949-1255 (online). Q1: SJR 1.095 (2024), impact 3.18,
h-index 45, categories Geography Planning and Development (Q1) and Management Monitoring Policy and
Law (Q1); Web of Science categories Regional and Urban Planning, Urban Studies, Environmental
Studies (all SSCI).

Scope: critical analysis of housing policy, systems and practice from a social science perspective,
placing housing policy in the context of other public policies. It "especially encourages" papers
contributing to comparative housing analysis, accepts national or sub-national work if the data,
arguments or policy implications are explicitly relevant to an international audience, and states
that it favourably receives articles which critically address methodological issues. Double anonymous
peer review, at least two referees, editor desk screen first.

Article types and lengths: scholarly articles typically 8,000 words; Policy Reviews up to 4,000 words
including references; Viewpoint papers around 2,500 words engaging critically with a current policy
or academic debate; book reviews.

**Is UK-37 in scope?** Yes, on the "critically address methodological issues" clause, and on the
substantive interest of possession and arrears measurement to housing policy. The weakness is that
UK-37 is no longer a four-jurisdiction paper, so the comparative hook is gone, and IJHP's readership
cares about the regulated versus non-regulated compression claim only insofar as it is about
tenure security and forbearance outcomes. A referee may ask "so what does this tell us about
housing policy?" and the honest answer is "that a quantity policy people quote cannot be quoted".
That is a legitimate IJHP answer, but it needs to be argued in housing-policy terms, not statistical
ones. The Viewpoint slot at 2,500 words is a real option and is a low-cost way to bank the finding.

### 1.3 Statistical Journal of the IAOS (SJIAOS)

Now published by SAGE (previously IOS Press). Journal of the International Association for Official
Statistics. Best quartile Q3 (2024), impact around 0.59, h-index 24.

Scope: supports the IAOS mission by publishing articles that promote the understanding and
advancement of official statistics and foster effective and efficient official statistical services
globally. Papers are expected to be of wide interest and "may or may not contain strictly original
material". All papers refereed. Research Articles must present novel work representing an important
advancement, with introduction, well-reported methodology, results and discussion.

Hard limit: papers of more than 30 manuscript pages including diagrams, tables and references are
normally not considered. Unstructured abstract of at most 200 words. Four to five keywords.

**Is UK-37 in scope?** Yes, and the "may or may not contain strictly original material" clause makes
SJIAOS the most tolerant venue on the ladder for a paper whose punchline is negative. The genre is
present: Berzofsky, Liao, Barnett-Ryan and Smith (2025) on a total data quality paradigm for official
statistics based on administrative data appeared here. The cost is prestige: SJIAOS is Q3, and it
carries less weight than JOS in the official-statistics community despite similar quartile.

### 1.4 Data and Policy

Cambridge University Press, open access, grew out of the Data for Policy conference. Q1 best quartile
(2024), SJR 0.622, h-index 15.

Scope: promotes a theory of *policy-data interactions* by publishing work that considers systems of
policy and data and their relationships, with emphasis on ethical, responsible and efficient use.
Explicitly welcomes contributors outside academia, including from international organisations and
government. Official statistics content is present in the journal.

Article types: Research Articles around 8,000 words; Commentaries around 4,000 words; Translational
Articles around 6,000 words; Data Papers around 8,000 words; Data and Policy Reports (invited);
Conference Papers. Expects data and code to be openly available, which UK-37 satisfies completely
(public MLAR workbook, deterministic Python, SEED=0).

**Is UK-37 in scope?** Yes, and Data and Policy is a better fit than its position on the user's
current ladder implies. The paper is exactly a policy-data interaction: a regulator's own perimeter
decision, taken for conduct-regulation reasons, silently destroyed the interpretability of a series
the same regulator publishes for market monitoring. That framing is the journal's core subject.
Q1, open access, open data expectation satisfied, 8,000 words. The weakness is that the statistical
core (quasi-Poisson dispersion, MDE floors) is heavier than the typical Data and Policy article, so
it would need to move to an appendix.

### 1.5 One further outlet worth considering

**Journal of the Royal Statistical Society Series A: Statistics in Society.** Oxford University
Press since 2023. ISSN 0964-1998 (print), 1467-985X (online). Q1, SJR 0.919, h-index around 90 to 97.
Scope: papers showing how statistical thinking, design and analyses play a vital role in all walks of
life and benefit society, with no restriction on subject matter; economics and finance, government
and politics, and law are all explicitly in remit. JRSS-A has a long tradition of publishing critical
appraisals of official and administrative series aimed at both statisticians and policy audiences.

This is the only outlet on the list that is simultaneously Q1, a statistics journal, and
constitutionally hospitable to a paper whose contribution is "here is why this published number
cannot be read as it appears". If the paper is going to be pitched at its strongest, JRSS-A is the
stretch target. The risk is a low acceptance rate and a referee pool that will want the diagnostic
generalised beyond one series.

Considered and rejected as targets:

- **Survey Methodology** (Statistics Canada). Excellent official-statistics venue but sampling and
  survey-error focused; MLAR is a regulatory census of lenders, not a survey. Poor fit.
- **Journal of Economic and Social Measurement** (IOS Press / SAGE). Scope is an almost perfect
  match: production, distribution and use of economic and societal statistical data, statistical
  methodology of economic and social measurement, and the uses to which statistical data may be put
  to the degree that those uses illustrate or affect the properties of the data. But it is a low
  visibility, low citation outlet and would not serve the programme's Q1 requirement. Keep as a
  last-resort floor below SJIAOS.
- **Harvard Data Science Review**. Rhetorically ideal for a "when can a number be read" essay, but
  the metrics position is unclear enough that it should not displace a checkable Q1.
- **Journal of Financial Stability / JBF / JHE**. Correctly abandoned. The paper no longer makes a
  finance claim.

### 1.6 The honest ranked ladder

Ranked on expected value to the programme, which weights (a) probability of acceptance for a paper
whose result is a determinate non-result, (b) quartile, (c) whether the referee pool will recognise
the genre.

1. **Journal of Official Statistics.** Best genre fit anywhere. Two in-journal precedents
   (Chen et al. 2020; Smith, van den Brakel and Horsfield 2024) mean the referees will not have to be
   taught what kind of paper this is. Research note fallback if the full article is resisted.
   Cost: Q3.
2. **Data and Policy.** Q1, open access, open data, and the policy-data-interaction framing is a
   genuinely better description of the paper than "survey methodology" is. Move the dispersion and
   MDE machinery to an appendix and lead with the regulator-broke-its-own-series narrative.
3. **International Journal of Housing Policy.** Q1 and the highest impact on the list, but the fit
   is conditional on rewriting the paper in housing-policy terms and losing most of the statistical
   apparatus. Realistically a Viewpoint (2,500 words) or Policy Review (4,000 words) rather than a
   full article, unless the possession-funnel substance can be rebuilt.
4. **Journal of the Royal Statistical Society Series A.** The stretch. Only worth a submission if the
   diagnostic is written as a general procedure with MLAR as the worked example, rather than as an
   MLAR paper with a method attached. High reject risk, high payoff.
5. **Statistical Journal of the IAOS.** The safety net. Most tolerant of a negative headline,
   explicitly allows non-original material, 30 page cap fits. Q3.
6. *(floor)* **Journal of Economic and Social Measurement.** Scope match, low visibility. Only if
   everything above declines.

### 1.7 Is the top choice wrong? Plainly

**Partly, yes.** The instinct to put JOS first is right on genre and wrong on programme economics.
JOS is Q3 in Statistics and Probability (SJR 0.407, 2024). The programme's stated target is Q1. Two
outlets on this list are Q1 and are in scope: Data and Policy and IJHP, plus JRSS-A as a stretch.
Ranking a Q3 journal first for a paper that has already survived two overturns and a terminal
underpowered verdict spends the paper's remaining life on a placement that does not count towards
the programme's own criterion.

Two honest counterweights:

- JOS is where this paper will be *understood*. The probability of a competent, genre-aware review is
  materially higher at JOS than at Data and Policy or IJHP, and a paper of this shape can be killed
  at a general-interest venue by a referee who reads "we could not decide" as "we found nothing".
- The quartile ranking of JOS understates its standing inside the official-statistics community. A
  JOS paper is a stronger line on a PhD-by-publication CV in this specific subfield than the SJR
  suggests.

**Recommendation.** Do not simply reorder. Do the following instead. Write the paper once, in the
JOS register, with the diagnostic stated as a general procedure and MLAR as the worked example.
Then take a deliberate decision at submission time between two doors: (i) JRSS-A first, JOS second,
Data and Policy third, if the diagnostic generalises cleanly and the programme wants the Q1;
(ii) JOS first if the priority is a fast, competent review and a definite placement. Do not send it
to IJHP as a full article unless the housing-policy substance is rebuilt, because the current paper
is a statistics paper wearing a housing coat and an IJHP referee will say so.

---

## TASK TWO. Precedents

Grouped by the claim they support. Items marked **[MUST CITE]** are the ones a referee at JOS,
SJIAOS or JRSS-A would explicitly name as missing.

### Strand A. A definitional or coding change creates a jump, and the trend cannot be read across it

- **[MUST CITE] Chen, Zeichner, Anderson, Espey, Kim and Feuer (2020), JOS.** The Joinpoint-Jump and
  Joinpoint-Comparability Ratio models. This is the closest published relative of UK-37 and it is in
  the target journal. Instantaneous coding changes cause sudden jumps in health statistics while the
  underlying continuous trend still carries information; the paper embeds a discontinuous jump in an
  otherwise continuous joinpoint model, estimating the jump size directly (Joinpoint-Jump) or from
  supplementary data (Joinpoint-Comparability Ratio). Worked on ICD-9 to ICD-10 cause of death coding
  changes and on cancer staging coding changes. UK-37's contrast: the Joinpoint-Comparability Ratio
  route requires supplementary data (a bridge-coding study) that the FCA never produced, and the
  Joinpoint-Jump route requires the counts to carry enough information to identify the jump, which
  the phi = 280.05 dispersion denies. That is precisely the gap UK-37 fills.

- **[MUST CITE] Anderson, Minino, Hoyert and Rosenberg (2001), National Vital Statistics Reports.**
  The canonical comparability-ratio methodology. The whole apparatus of "you may not compare across
  this change until we have measured the change" comes from here. Also the source of the standard
  interpretive rule that UK-37 uses on the bridge segment.

- **ONS bridge-coding and comparability-ratio practice for England and Wales.** Rooney, Griffiths and
  Cook (2002) on preliminary bridge-coding results for ICD-10; Brock, Griffiths and Rooney (2006) on
  the impact of ICD-10 on respiratory mortality trends; ONS's published indicative comparability
  ratios between MUSE 5.5 and MUSE 5.8. Critically, published ONS guidance states the interpretive
  rule directly: where a comparability ratio's confidence interval includes 1, the difference in
  deaths allocated to that cause is not statistically significant. UK-37's `rho_bridge = 2.0040` with
  interval [0.733, 5.481] spanning 1.00 is exactly this situation, and citing the official rule
  turns the workspace result from an arbitrary threshold into conformity with established national
  statistical practice. This is a high-value citation.

- **von Bromssen, Folster, Futter and McEwan (2018), Environmental Monitoring and Assessment.**
  Statistical models for evaluating suspected artefacts in long-term environmental monitoring data.
  Important because of what it concludes: artificial level shifts are hard to quantify; if a shift
  coincides with a slower trend the two effects cannot be separated and shift estimates are both
  biased and highly variable; posterior adjustment is therefore problematic and can leave a series
  that can no longer support trend analysis; parallel running of old and new methods is the remedy.
  That is the general form of UK-37's finding, established in a different domain, and it protects the
  paper from the charge that "you just failed to adjust properly".

### Strand B. Survey and instrument redesign discontinuities in official statistics

- **[MUST CITE] van den Brakel, Smith and Compton (2008), Survey Research Methods.** Quality
  procedures for survey transitions: experiments, time series and discontinuities. The single most
  important precedent for UK-37's *shape*, because it is the paper that already asks the question
  UK-37 answers for MLAR: how do you quantify the effect of a redesign, and what significance and
  power do you have to detect it? It sets out the parallel-run embedded experiment as the gold
  standard and reviews design and analysis of experiments embedded in ongoing surveys. A JOS referee
  will absolutely name this if it is missing.

- **[MUST CITE] van den Brakel and Roels (2010), Annals of Applied Statistics.** Intervention
  analysis with state-space models to estimate discontinuities due to a survey redesign. The
  model-based route to a discontinuity estimate when no parallel run exists. UK-37 must say why the
  state-space route does not rescue the MLAR series, and the honest answer is the dispersion: the
  intervention effect is not identified at any useful precision.

- **Smith, van den Brakel and Horsfield (2024), JOS 40(4):748-782.** Estimation of discontinuities
  from the introduction of tablet based data collection on the ONS International Passenger Survey.
  Recent, in the target journal, on a UK series, doing the positive version of what UK-37 says cannot
  be done here. Cite as the contrast case.

- **Pannuzi et al. (2020), JOS.** Investigating the effects of the Household Budget Survey redesign
  on consumption and inequality estimates: the Italian experience. Secondary, useful as a further
  in-journal instance of the genre.

### Strand C. Administrative and register data quality frameworks

These establish that "can this administrative series bear this comparison" is a recognised research
question with an established vocabulary, which is what makes UK-37 a contribution rather than a
complaint.

- **[MUST CITE] Zhang (2012), Statistica Neerlandica 66(1):41-63.** Topics of statistical theory for
  register-based statistics and data integration. The two-phase life-cycle model for integrated
  microdata, providing a framework for potential error sources and for quality assessment beyond the
  ideal of error-free data. The standard theoretical citation.
- **[MUST CITE] Reid, Zabala and Holmberg (2017), JOS 33:477-511.** Extending TSE to administrative
  data: a quality framework and case studies from Stats NZ. Three-phase assessment (single source,
  integrated dataset, estimation and output). In the target journal.
- **Groen (2012), JOS 28:173-198.** Sources of error in survey and administrative data: the
  importance of reporting procedures. Shows that differences between two administrative or
  survey estimates are largely driven by *reporting* differences rather than by the underlying
  phenomenon. Directly on point for MLAR, where the lenders themselves classify a loan as regulated
  or non-regulated and the classification rule moved.
- **Berzofsky, Liao, Barnett-Ryan and Smith (2025), SJIAOS 41(2):205-215.** A total data quality
  paradigm for official statistics based on administrative data, with an NIBRS case study.
  The most recent framework paper; also the natural citation if SJIAOS becomes the target.

### Strand D. Overdispersion and what it does to identification

- **Wedderburn (1974), Biometrika 61(3):439-447.** Quasi-likelihood. The origin of the quasi-Poisson
  variance function that UK-37's phi estimates.
- **Breslow (1984), JRSS-C 33(1):38-44.** Extra-Poisson variation in log-linear models, applied to
  tables of frequencies and rates. This is the closest classical antecedent to what UK-37 is doing:
  fitting a log-linear model to a table of counts and finding that the Poisson variance is
  badly wrong.
- **Cameron and Trivedi (1990), Journal of Econometrics 46(3):347-364.** Regression-based tests for
  overdispersion in the Poisson model. The formal test.
- **Ver Hoef and Boveng (2007), Ecology 88(11):2766-2772.** Quasi-Poisson versus negative binomial:
  linear versus quadratic mean-variance relations, and the demonstration that the choice can change
  the estimated covariate effects. UK-37 must justify quasi-Poisson over negative binomial and this
  is the citation that makes that a reasoned choice rather than a default.

### Strand E. Power, minimum detectable effect, and the discipline of not over-reading a null

- **[MUST CITE] Signorini (1991), Biometrika 78(2):446-450.** Sample size for Poisson regression.
  The sample-size and power formula for Poisson regression whose parameters explicitly include an
  over-dispersion parameter phi alongside alpha, power and the slope. This is the exact reference
  underwriting UK-37's `MDE80 = 9.047` computed at phi = 280.05, and it is the reason the paper can
  say "at phi = 1 these same counts would have decided it" without hand-waving.
- **Shieh (2001), Biometrika 88(4):1193-1199.** Sample size calculations for logistic and Poisson
  regression models. The refinement of Whittemore and Signorini; cite for the Wald-test sample-size
  formula.
- **[MUST CITE] Hoenig and Heisey (2001), The American Statistician 55(1):19-24.** The abuse of
  power. Essential defensive citation. It warns against computing power from the results of a
  completed study, and UK-37 must be explicit that it reports a *design-based minimum detectable
  effect* using the observed dispersion as a variance input, not a retrospective observed power.
  Omitting this invites the single most damaging referee objection available.
- **Altman and Bland (1995), BMJ 311:485.** Absence of evidence is not evidence of absence. Cite for
  the general point that a wide interval is not a null result. STRUCK 2026-08-02: the gloss that
  previously stood here named the restricted point estimate and framed the paper's lead as a double
  refusal. Both are withdrawn; the original wording is preserved in the struck-record section at the
  foot of this file. Use the certified M22 and M23 sentences instead, each on its own, and name no
  point value.
- **Lakens (2017), Social Psychological and Personality Science 8(4):355-362.** Equivalence tests.
  Cite when explaining why the paper does *not* claim equivalence either: the interval
  [0.775, 16.884] is far too wide for any equivalence bound, which is itself the finding.

### Strand F. Structural break detection and level-shift handling

- **Bai and Perron (1998), Econometrica 66(1):47-78.** Estimating and testing linear models with
  multiple structural changes, including breaks at unknown dates. The reference for UK-37's break
  scan and for the fact that the scan fires at 2025Q1 through Q4 as well as at the documented 2016Q1.
- **Findley, Monsell, Bell, Otto and Chen (1998), JBES 16(2):127-152.** New capabilities and methods
  of X-12-ARIMA. The official-statistics standard for handling level shifts and additive outliers via
  regression variables during pre-adjustment. Cite to show the paper knows the operational remedy
  and to explain why a level-shift regressor at 2016Q1 does not save the estimand: it absorbs the
  jump but does not restore the comparability of the two books' definitions.
- **McCrary (2008), Journal of Econometrics 142(2):698-714.** Manipulation of the running variable in
  the RD design: a density test. Cite for the *epistemic form* of the contribution. McCrary's test is
  a diagnostic for deciding when an observed discontinuity cannot be given a causal reading. UK-37 is
  the same move applied to a definitional rather than a behavioural discontinuity, and framing it
  this way tells an econometrics-literate referee immediately what kind of object the paper is.
- **Sant'Anna and Xu, "Difference-in-Differences with Compositional Changes", arXiv:2304.13925.**
  Optional. The MLAR contrast is a ratio of book-level compressions, that is, a
  difference-in-differences on repeated cross-sections, and the 2016Q1 move is a compositional change
  in one arm. Cite only if the paper formalises the estimand as a DiD.

### Strand G. Perimeter, reclassification and the fix that official statistics already uses

- **[MUST CITE] FCA and Bank of England, MLAR Technical Notes.** The paper's own primary
  methodological source, and it is far richer than the workspace note currently uses. Verified
  content, paragraph numbering as in the published PDF:
  - Para 4: a regulated loan is a loan to an individual secured by a first charge on residential
    property for the use of the borrower or a close relative; from 21 March 2016 second charge
    lending is included in regulated lending.
  - Para 5: second charge lending is included in non-regulated lending until 20 March 2016.
  - Para 6: **a second, slower perimeter move in the same quarter.** From 21 March 2016 legacy first
    charge Consumer Credit Act mortgages can be classified as regulated, and all such loans will be
    classified as regulated by 21 March 2017. The notes state this produces a gradual shift over time
    from non-regulated to regulated. This is decisive for UK-37: the 2016 break is not a clean single
    step, it has a documented twelve-month smear, which independently justifies excising a bridge
    window rather than fitting a point level shift.
  - Para 14: arrears are contractual payments overdue at the reporting date, but only where actual
    arrears are 1.5 per cent or more of the current loan balance. The denominator is threshold-defined.
  - Para 19: a possession is any method by which, in an arrears case, the lender takes the secured
    property into possession, including a court Possession Order and voluntary surrender, and
    including Receiver of Rent appointments.
  - Paras 20 and 21: the 1.5 per cent threshold replaced an earlier 2.5 per cent threshold.
  - Paras 22 and 23: loan accounts in arrears is not the number of borrowers in arrears; it includes
    second and subsequent charge loans and some further advance loans.
  - Paras 24 and 25: **a numerator and denominator unit inconsistency that bites hardest exactly
    where the perimeter moved.** Possessions are counted on loan accounts, not borrowers; where a
    borrower has first and second charge loans with separate lenders, it will not always be the case
    that both lenders report their loan accounts as a possession. Second charge loans therefore enter
    the arrears denominator more reliably than they enter the possessions numerator. That is a
    *structural downward bias on the possessions-per-arrears-case ratio for exactly the population
    that moved across the perimeter in 2016Q1*. This is the strongest single new argument available
    to the paper and it comes from the regulator's own notes.
  - Also para 8: securitisation reclassification between securitised and unsecuritised portfolios,
    affecting tables 1.4 and 1.6. A second, independent reclassification in the same publication.

- **[MUST CITE] Directive 2014/17/EU (Mortgage Credit Directive), and its UK implementation with
  effect from 21 March 2016.** The reason the perimeter moved. Establishes that the move was taken
  for consumer-protection reasons and had no statistical intent, which is the paper's central point:
  a conduct-regulation decision silently destroyed the interpretability of a market-monitoring
  series produced by the same body.

- **ECB, Manual on MFI balance sheet statistics.** The comparison case that shows the fix exists.
  Euro area monetary statistics separate outstanding amounts from transactions and publish explicit
  *reclassification adjustments* so that a perimeter change does not contaminate a growth rate.
  The FCA/BoE MLAR statistics publish no reclassification adjustment for the 21 March 2016 move. This
  is the recommendation the paper should end on, and citing an existing operating standard makes it a
  concrete proposal rather than a wish.

- **UK Statistics Authority, Code of Practice for Statistics, Edition 2.0.** The normative frame,
  with exact locators verified from the published PDF:
  - Q1.4 requires source data to be consistent over time and comparable, wherever possible.
  - Q2.2 requires recognised standards, classifications and definitions, and requires users to be
    given reasons for deviations and explanations of implications for use.
  - Q2.5 requires advance notice of changes to methods, a consistent time series with back series
    where possible, and that users be made aware of the nature and extent of the change.
  - Q3.3 requires quality, including coherence and comparability, to be monitored and reported
    regularly, and requires uncertainty in estimates to be clearly explained.
  - V4.5 requires producers to consider the likely impact of improvements on comparability and
    coherence.
  MLAR satisfies the disclosure half of Q2.5 (the Notes sheet dates the change) and not the
  reconstruction half (no back series, no bridge, no reclassification adjustment). The paper's
  policy recommendation writes itself against Q2.5 and Q3.3.

- **Government Analysis Function, Communicating quality, uncertainty and change.** The operational
  UK guidance behind Q2.5, applying to administrative as well as survey sources.

- **Eurostat, ESS handbook for quality and metadata reports, 2020 edition (KS-GQ-19-006).** The
  European standard for reporting on administrative and multi-source processes. Cite for the
  comparability-over-time quality dimension.

### Strand H. Domain-adjacent precedents, useful for the introduction

- **Police recorded crime and the National Crime Recording Standard, England and Wales.** The best
  known UK case of a recording-practice change making a headline series uninterpretable against its
  own history, and of a parallel independent measure (the Crime Survey) being preferred for long-run
  trends precisely because it is unaffected by recording change. The Office for Statistics Regulation
  systemic review of police recorded crime quality is the citable official document; a 2025 PLOS ONE
  article on conflicting violent-crime trends between police recorded crime and the Crime Survey
  since 2010 is the citable peer-reviewed treatment.
- **Statutory homelessness in England, P1E to H-CLIC, April 2018.** The Homelessness Reduction Act
  2017 changed the legal duties and the collection at the same moment, and the department itself
  states the new figures are not comparable with the previous series. The single closest
  *housing-policy* analogue, and the one to lead with if IJHP becomes the target.
- **Claimant count and Universal Credit rollout.** The UK case where a perimeter change to an
  administrative benefit population made a headline labour-market series misleading enough that ONS
  removed it from bulletins and DWP built an alternative modelled series. The closest analogue to
  the *remedy* UK-37 recommends.
- **Aron and Muellbauer (2016), Journal of Urban Economics 94:32-53.** Modelling and forecasting
  mortgage delinquency and foreclosure in the UK, 1983 to 2014, with latent variables for shifts in
  lenders' forbearance policy and loan quality. The reference point for what the UK arrears and
  possessions series has been used *for*, and therefore for what a break costs.
- **Buchak, Matvos, Piskorski and Seru (2018), Journal of Financial Economics 130(3):453-483.**
  Fintech, regulatory arbitrage and the rise of shadow banks. Cite once, in the introduction, to
  establish that regulated versus non-regulated comparisons are a live research object whose
  measurement therefore matters. Do not lean on it; UK-37 is not a finance paper any more.

### Gap the paper fills

No paper found this session combines (i) a documented perimeter break in an official series with
(ii) a dispersion-based minimum detectable effect showing the contrast is undecidable at any window,
to reach (iii) a determinate double refusal in which neither the headline nor the withdrawal is
licensed. van den Brakel, Smith and Compton (2008) come closest by raising power for discontinuity
detection; Chen et al. (2020) come closest on the break-adjustment machinery. The combination is
open. That is the paper.

---

## TASK THREE. References

Verification legend:
`[V]` full bibliographic detail confirmed against at least one authoritative record this session.
`[V-partial]` existence and core detail (authors, year, title, venue, volume, pages) confirmed;
the DOI was not directly observed and must be added from the publisher record before submission.
`[V-doc]` official document verified by direct retrieval of the file this session, including quoted
paragraph content.
`[V-listing]` existence confirmed from a publisher or index listing only; check pagination before use.

### Peer-reviewed journal articles

1. `[V]` Chen, H.-S., Zeichner, S., Anderson, R. N., Espey, D. K., Kim, H.-J. and Feuer, E. J. (2020).
   The Joinpoint-Jump and Joinpoint-Comparability Ratio Model for Trend Analysis with Applications to
   Coding Changes in Health Statistics. *Journal of Official Statistics*, 36(1), 49-62.
   DOI: 10.2478/jos-2020-0003. PMID 32713989; PMC7380682.

2. `[V]` Smith, P. A., van den Brakel, J. and Horsfield, G. (2024). Estimation of Discontinuities from
   the Introduction of Tablet Based Data Collection on the International Passenger Survey.
   *Journal of Official Statistics*, 40(4), 748-782. DOI: 10.1177/0282423X241275836.

3. `[V]` van den Brakel, J. and Roels, J. (2010). Intervention analysis with state-space models to
   estimate discontinuities due to a survey redesign. *The Annals of Applied Statistics*, 4(2),
   1105-1138. DOI: 10.1214/09-AOAS305. Preprint arXiv:1011.2328.

4. `[V-partial]` van den Brakel, J. A., Smith, P. A. and Compton, S. (2008). Quality procedures for
   survey transitions: experiments, time series and discontinuities. *Survey Research Methods*, 2(3),
   123-141. ISSN 1864-3361. Open access via the SRM OJS platform. DOI not observed.

5. `[V]` Zhang, L.-C. (2012). Topics of statistical theory for register-based statistics and data
   integration. *Statistica Neerlandica*, 66(1), 41-63. DOI: 10.1111/j.1467-9574.2011.00508.x.

6. `[V-partial]` Reid, G., Zabala, F. and Holmberg, A. (2017). Extending TSE to Administrative Data:
   A Quality Framework and Case Studies from Stats NZ. *Journal of Official Statistics*, 33(2),
   477-511. DOI not observed (Sciendo era, expected form `10.1515/jos-2017-00NN`); confirm before use.

7. `[V-partial]` Groen, J. A. (2012). Sources of Error in Survey and Administrative Data: The
   Importance of Reporting Procedures. *Journal of Official Statistics*, 28(2), 173-198. DOI not
   observed. Author copy hosted by Statistics Sweden.

8. `[V]` Berzofsky, M. E., Liao, D., Barnett-Ryan, C. and Smith, E. L. (2025). A total data quality
   paradigm for official statistics based on administrative data. *Statistical Journal of the IAOS*,
   41(2), 205-215. DOI: 10.1177/18747655251337671.

9. `[V]` von Bromssen, C., Folster, J., Futter, M. and McEwan, K. (2018). Statistical models for
   evaluating suspected artefacts in long-term environmental monitoring data.
   *Environmental Monitoring and Assessment*, 190, article 558. DOI: 10.1007/s10661-018-6900-3.
   PMID 30159677; PMC6133026. (Note: article number confirmed as the 2018 volume 190 record; verify
   the article number formatting against the publisher record.)

10. `[V]` Wedderburn, R. W. M. (1974). Quasi-likelihood functions, generalized linear models, and the
    Gauss-Newton method. *Biometrika*, 61(3), 439-447. DOI: 10.1093/biomet/61.3.439.

11. `[V]` Breslow, N. E. (1984). Extra-Poisson Variation in Log-Linear Models.
    *Journal of the Royal Statistical Society, Series C (Applied Statistics)*, 33(1), 38-44.
    DOI: 10.2307/2347661.

12. `[V]` Cameron, A. C. and Trivedi, P. K. (1990). Regression-based tests for overdispersion in the
    Poisson model. *Journal of Econometrics*, 46(3), 347-364.
    DOI: 10.1016/0304-4076(90)90014-K (derived from ScienceDirect PII 030440769090014K; confirm).

13. `[V]` Ver Hoef, J. M. and Boveng, P. L. (2007). Quasi-Poisson vs. Negative Binomial Regression:
    How Should We Model Overdispersed Count Data? *Ecology*, 88(11), 2766-2772.
    DOI: 10.1890/07-0043.1. PMID 18051645.

14. `[V-partial]` Signorini, D. F. (1991). Sample size for Poisson regression. *Biometrika*, 78(2),
    446-450. Oxford Academic record confirmed. DOI not observed (expected form
    `10.1093/biomet/78.2.446`); confirm before use.

15. `[V-partial]` Shieh, G. (2001). Sample size calculations for logistic and Poisson regression
    models. *Biometrika*, 88(4), 1193-1199. Oxford Academic record confirmed. DOI not observed.

16. `[V]` Hoenig, J. M. and Heisey, D. M. (2001). The Abuse of Power: The Pervasive Fallacy of Power
    Calculations for Data Analysis. *The American Statistician*, 55(1), 19-24.
    DOI: 10.1198/000313001300339897.

17. `[V-partial]` Altman, D. G. and Bland, J. M. (1995). Statistics notes: Absence of evidence is not
    evidence of absence. *BMJ*, 311(7003), 485. Published 19 August 1995. PMC2550545. DOI not
    observed (expected form `10.1136/bmj.311.7003.485`); confirm before use.

18. `[V]` Lakens, D. (2017). Equivalence Tests: A Practical Primer for t Tests, Correlations, and
    Meta-Analyses. *Social Psychological and Personality Science*, 8(4), 355-362.
    DOI: 10.1177/1948550617697177.

19. `[V-partial]` Bai, J. and Perron, P. (1998). Estimating and Testing Linear Models with Multiple
    Structural Changes. *Econometrica*, 66(1), 47-78. JSTOR stable URL 2998540. DOI not observed
    (expected form `10.2307/2998540`).

20. `[V]` Findley, D. F., Monsell, B. C., Bell, W. R., Otto, M. C. and Chen, B.-C. (1998). New
    Capabilities and Methods of the X-12-ARIMA Seasonal-Adjustment Program.
    *Journal of Business and Economic Statistics*, 16(2), 127-152.
    DOI: 10.1080/07350015.1998.10524743. (Some indexes give 127-177, which includes the published
    discussion; use 127-152 for the article itself and check against the publisher record.)

21. `[V]` McCrary, J. (2008). Manipulation of the running variable in the regression discontinuity
    design: A density test. *Journal of Econometrics*, 142(2), 698-714.
    DOI: 10.1016/j.jeconom.2007.05.005.

22. `[V-partial]` Aron, J. and Muellbauer, J. (2016). Modelling and forecasting mortgage delinquency
    and foreclosure in the UK. *Journal of Urban Economics*, 94, 32-53. DOI not observed. Also CEPR
    Discussion Paper 11236 and Oxford Economics Series Working Paper.

23. `[V]` Buchak, G., Matvos, G., Piskorski, T. and Seru, A. (2018). Fintech, regulatory arbitrage,
    and the rise of shadow banks. *Journal of Financial Economics*, 130(3), 453-483.
    DOI: 10.1016/j.jfineco.2018.03.011. Also NBER Working Paper 23288.

24. `[V-listing]` Pannuzi, N. et al. (2020). Investigating the Effects of the Household Budget Survey
    Redesign on Consumption and Inequality Estimates: the Italian Experience.
    *Journal of Official Statistics*, June 2020 issue. Full author list, volume, issue and pages NOT
    verified this session. Do not cite until checked.

25. `[V-listing]` Lehtonen, R. (2025). First Forty Years of Journal of Official Statistics.
    *Journal of Official Statistics*. DOI: 10.1177/0282423X251352293. Volume, issue and pages not
    observed. Useful only as a scope-and-history citation for the cover letter; check before citing
    in the manuscript.

26. `[V-listing]` Conflicting trends in violent crime measured by police recorded crime and the crime
    survey in England and Wales since 2010. *PLOS ONE*, published 4 June 2025.
    DOI: 10.1371/journal.pone.0324272. Author list NOT verified this session. Verify authors before
    citing.

27. `[V-listing]` Preprint, optional: Sant'Anna, P. H. C. and Xu, Q. Difference-in-Differences with
    Compositional Changes. arXiv:2304.13925, v3 dated 14 November 2025. A journal version appears in
    *Journal of Econometrics* (ScienceDirect PII S0304407625002003) but the volume, issue and pages
    were NOT verified; cite the arXiv version, or verify the journal record first.

### Official methodological documents

28. `[V-doc]` Financial Conduct Authority and Bank of England. *Mortgage Lenders and Administrators
    Return: Technical Notes*. PDF, embedded document title "Mortgage Lenders & Administrators Return
    - Technical notes", author metadata "FCA", created 19 May 2017, last modified 13 September 2021.
    3 pages, numbered paragraphs 1 to 25. Retrieved 1 August 2026 from
    `https://www.fca.org.uk/publication/data/mlar-statistics-technical-notes.pdf`.
    Content verified by direct extraction: paras 4, 5 and 6 (perimeter), 8 (securitisation
    reclassification), 14 (1.5 per cent arrears threshold), 15 to 18 (concessions, formal
    arrangements, capitalisations), 19 (possession definition including Receivers of Rent), 20 and 21
    (2.5 per cent to 1.5 per cent threshold change), 22 to 25 (loan-account rather than borrower
    counting, and asymmetric reporting of second charge possessions). **This is the paper's primary
    methodological citation and it should be cited by paragraph number.**

29. `[V-listing]` Financial Conduct Authority. *FCA Handbook, SUP 16 Annex 19B: Notes for completion
    of the Mortgage Lenders and Administrators Return (MLAR)*. Live version at
    `https://handbook.fca.org.uk/handbook/sup16/sup16s36`; the version in force from 21 March 2016 is
    archived at `https://api-handbook.fca.org.uk/files/form/sup/SUP_16_ann_19B_20160321.pdf`.
    URLs observed in search results but the documents were NOT retrieved this session. Retrieve and
    verify the definitional wording before quoting. The dated 2016-03-21 archive is the single most
    valuable unverified item on this list, because it is the rule text in force on the break date.

30. `[V-listing]` Bank of England. *Notes for completion of the Mortgage Lenders and Administrators
    Return (MLAR)*, June 2017 version, at
    `https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/crd-iv/mlar-notes-june-2017`.
    Not retrieved this session.

31. `[V-doc]` UK Statistics Authority (2018). *Code of Practice for Statistics: Ensuring official
    statistics serve the public*, Edition 2.0. 40 pages. Retrieved 1 August 2026 from
    `https://code.statisticsauthority.gov.uk/wp-content/uploads/2018/02/Code-of-Practice-for-Statistics.pdf`.
    Practices verified by direct extraction: Q1.4, Q2.2, Q2.4, Q2.5, Q3.1, Q3.2, Q3.3, Q3.4, Q3.5,
    V3.3, V4.5. Cite by practice number. Note: a later edition may be current; check the Authority's
    site for the edition in force at submission and re-verify the practice numbering if it has moved.

32. `[V-partial]` Anderson, R. N., Minino, A. M., Hoyert, D. L. and Rosenberg, H. M. (2001).
    Comparability of cause of death between ICD-9 and ICD-10: Preliminary estimates.
    *National Vital Statistics Reports*, 49(2). National Center for Health Statistics, Hyattsville,
    Maryland. Page range not observed; the report is at
    `https://www.cdc.gov/nchs/data/nvsr/nvsr49/nvsr49_02.pdf`. NCHS also maintains final comparability
    ratios for 113 selected causes of death.

33. `[V-listing]` Rooney, C., Griffiths, C. and Cook, L. (2002). The implementation of ICD-10 for
    cause of death coding: some preliminary results from the bridge coding study.
    *Health Statistics Quarterly*, 13. Page range NOT verified. Check before citing.

34. `[V-partial]` Brock, A., Griffiths, C. and Rooney, C. (2006). The impact of introducing ICD-10 on
    analysis of respiratory mortality trends in England and Wales.
    *Health Statistics Quarterly*, 29, 9-17. Spring 2006. PMID 16523676.

35. `[V-listing]` Office for National Statistics. *Indicative comparability ratios for underlying
    cause of death by ICD-10 chapter and leading cause of death between MUSE 5.5 and MUSE 5.8*
    (dataset), and *Cause of death coding in mortality statistics, software changes: January 2020*
    (article). ONS website. URLs observed; pages not retrieved this session. The published ONS
    interpretive rule (a comparability ratio whose confidence interval includes 1 indicates no
    statistically significant difference) is the item to verify and quote, because it is what
    licenses UK-37's reading of `rho_bridge = 2.0040`, CI [0.733, 5.481].

36. `[V-listing]` European Central Bank. *Manual on MFI balance sheet statistics*. Editions observed:
    January 2019 and February 2024, both on ecb.europa.eu. Reclassification adjustments are the
    relevant mechanism. Not retrieved this session; retrieve the current edition and cite the
    reclassification-adjustment section by chapter.

37. `[V-listing]` Eurostat (2020). *European Statistical System (ESS) handbook for quality and
    metadata reports, 2020 edition*. Publication code KS-GQ-19-006. Includes new material on
    administrative data and multi-source processes.

38. `[V-listing]` Government Analysis Function (Government Statistical Service).
    *Communicating quality, uncertainty and change*. Latest version published late 2018, updating the
    2014 *Communicating uncertainty and change* guidance. Applies to survey, census, administrative
    and commercial sources.

39. `[V-listing]` Office for Statistics Regulation. *The quality of police recorded crime statistics
    for England and Wales* (systemic review). URL observed at osr.statisticsauthority.gov.uk.

40. `[V-listing]` Ministry of Housing, Communities and Local Government. *Changes to statutory
    homelessness statistics: user note* (2018), on the P1E to H-CLIC transition. URL observed at
    assets.publishing.service.gov.uk. Confirms the department's own statement that the new figures
    are not comparable with the previous series.

41. `[V-listing]` Office for National Statistics. *Claimant count QMI*, and
    *Revisions to the claimant count from the inclusion of full Universal Credit service claimants*.
    ONS methodology pages. URLs observed.

42. `[V-listing]` Directive 2014/17/EU of the European Parliament and of the Council on credit
    agreements for consumers relating to residential immovable property (Mortgage Credit Directive).
    The Directive certainly exists and UK implementation took effect on 21 March 2016 (independently
    confirmed by MLAR Technical Notes paras 4 to 6). The Official Journal citation (OJ L reference,
    date and page range) was NOT verified this session; retrieve from EUR-Lex before citing.

43. `[V-listing]` HM Treasury (2015). *Implementation of the EU Mortgage Credit Directive: summary of
    responses*. URL observed at assets.publishing.service.gov.uk. Not retrieved.

### Books and standard texts

44. `[V-listing]` McCullagh, P. and Nelder, J. A. (1989). *Generalized Linear Models*, 2nd edition.
    Chapman and Hall, London. Monographs on Statistics and Applied Probability 37. The book is
    standard and certain; the exact series number and ISBN were not re-verified this session.

45. `[V-listing]` Cameron, A. C. and Trivedi, P. K. (2013). *Regression Analysis of Count Data*,
    2nd edition. Cambridge University Press. Econometric Society Monograph. Not re-verified this
    session; check the monograph number and ISBN before citing.

### Deliberately NOT cited, and why

- No claim is made about a peer-reviewed article evaluating the 2008 Mortgage Pre-Action Protocol's
  effect on the England and Wales possession series. A New Law Journal item was mentioned in a search
  result but was not verified and is not a research citation. Left out.
- No specific FCA Policy Statement number for the Mortgage Credit Directive final rules is given,
  because no PS number was verified this session. Do not invent one.
- No SJR or impact figure is asserted for Harvard Data Science Review, because none was checked.
- No Bank of England Quarterly Bulletin article on mortgage arrears measurement is cited, because
  none was located this session.
- The Council of Mortgage Lenders arrears series is referred to only via MLAR Technical Notes
  para 23, which states the CML basis differs and uses a 2.5 per cent threshold. No separate CML
  methodological document is cited because none was verified.

---

## Framing advice for the manuscript

1. **Name the object in the title.** The paper is a decidability diagnostic, not a study of mortgage
   possessions. Something in the register of "When can a regulated versus non-regulated comparison be
   read? A perimeter-and-dispersion diagnostic for administrative ratio series, with an application
   to UK mortgage possessions". Whatever the wording, the diagnostic must be the subject and MLAR the
   object, or the paper reads as a failed finance paper.

2. **STRUCK 2026-08-02. Do not use this advice.** The item that stood here told the writer to lead
   with a double refusal and named a restricted point estimate. The framing was overturned at C24
   and the point estimate is on the withdrawal target list. The original wording is preserved in the
   struck-record section at the foot of this file. What may be written instead is the certified pair,
   separately and without any point value: M22, that the governing interval's upper-to-lower bound
   ratio exceeds 2.20 under every dispersion choice the register enumerates, so it cannot separate
   the ladder's thresholds; and M23, that of the three registered reclassification conditions the
   first two hold and the third fails. Neither may be packaged as the paper's lead, and no sentence
   may assert what the two of them jointly license.

3. **Two independent failures, presented as a sieve.** Structure the contribution as an ordered test:
   (i) is there a documented perimeter or definitional move inside the comparison window, evidenced
   from the producer's own metadata rather than inferred from the data? (ii) if the contaminated
   window is excised, do the surviving label-stable segments carry enough information to resolve the
   question, judged against a pre-specified MDE? MLAR fails both: the 2016Q1 move is documented in
   the producer's Notes sheet and confirmed by MLAR Technical Notes paras 4 to 6, and after excision
   the dispersion floor gives `SE(ln rho_stable) = 0.786` against a 0.20 floor and `MDE80 = 9.047`.
   Presenting it as a sieve makes it portable to other series, which is what a methods journal wants
   and what JRSS-A would require.

4. **Use the "at phi = 1 it would have decided" counterfactual as the paper's hinge.** It is the
   cleanest possible demonstration that the failure is a property of the *series* and not of the
   analyst's sample size, and it is exactly what Signorini's formula, with phi as an explicit
   parameter, is for.

5. **Kill the COVID objection early.** The dispersion is present in the pre-2016 segment at
   phi = 152.79. Put that in the abstract.

6. **Exploit MLAR Technical Notes paras 24 and 25.** The asymmetric reporting of second charge
   possessions is a documented, regulator-stated reason why the possessions numerator and the arrears
   denominator do not cover the same population, and it bites hardest on precisely the loans that
   crossed the perimeter in 2016Q1. This turns the perimeter finding from "the composition changed"
   into "the composition changed in a direction that mechanically depresses the very ratio being
   compared". This has not, as far as this session could establish, been made in print, and it is the
   strongest new argument available.

7. **Use MLAR Technical Notes para 6 to justify the excised bridge.** The legacy first-charge CCA
   reclassification is documented as gradual and complete only by 21 March 2017. A point level shift
   at 2016Q1 is therefore the wrong model on the producer's own account, and excising a bridge window
   is the correct one. This pre-empts the obvious referee demand to just fit a level-shift regressor.

8. **End on the fix, not on the complaint.** The recommendation is concrete and has a working
   precedent: publish reclassification adjustments alongside stocks, as the ECB does for MFI balance
   sheet statistics, and satisfy Code of Practice Q2.5 by providing a back series across the
   21 March 2016 perimeter move. A measurement paper that ends with an implementable proposal to a
   named producer is a much stronger paper than one that ends with a warning.

9. **Cite the ONS comparability-ratio interpretive rule for the bridge interval.** `rho_bridge`
   spanning 1.00 is not an ad hoc threshold; it is the same rule ONS applies to its own comparability
   ratios. Say so.

10. **Do not use the word "underpowered" in the abstract without immediately defining it as a
    design-based MDE.** A general-audience referee will read "underpowered" as "small sample", which
    is the one thing this is not. The counts are large; the variance is the problem.

---

## STRUCK 2026-08-02, and why. The record of two withdrawals in this file

Appended after `attacks/CERTIFICATION-REPAIR-ROUND.md` (round 4) and the
repository withdrawal sweep. The two items below were live in this file, one as
a reference gloss and one as drafting advice the writer was being told to
follow. Both are struck. They are preserved verbatim here rather than deleted,
because protocol v2 requires the record of a strike to survive the strike, and
because a reader of the file needs to know what the advice used to say in order
to recognise it if it has already leaked into a draft.

Nothing in this section is guidance. Nothing in it may be quoted, reused or
carried into any draft.

### Struck item 1. Strand E, the Altman and Bland gloss

Original wording, verbatim:

> Absence of evidence is not evidence of absence. The one sentence that licenses
> UK-37's adjudicated double refusal: neither reporting `rho_stable = 3.62` nor
> withdrawing the contrast as an artefact is supported.

Why struck. Two defects, either sufficient. First, it names the restricted point
estimate, which is on the withdrawal target list at D21 and again at D-Group 5
entry D30 of `SPEC-MEASUREMENT.md`, in any form including a bracketed, weakened
or illustrative one. Second, the double-refusal framing was overturned at C24;
the two refusals are certified individually, at M22 and M23, and nothing
certifies the conjunction or licenses a single sentence built on it.

The reference itself is unaffected and stays in the list.

### Struck item 2. Framing advice item 2

Original wording, verbatim:

> Lead with the double refusal, do not bury it. The adjudicated result is
> unusual and it is the selling point: the data license neither the headline
> (`rho_full = 5.6965`, or the restricted `rho_stable = 3.62`) nor the
> withdrawal. Frame this as a determinate verdict with two named sides, and
> anchor it on Altman and Bland (1995) and Hoenig and Heisey (2001).

Why struck. Same two defects, and worse in kind than item 1, because this is an
instruction to the writer rather than a note beside a citation. It tells the
writer to lead the paper on the framing C24 overturned, and it supplies the
struck point estimate in the same breath. It survived three rounds of
certification because the sweep before round 4 did not read this file as a
current surface.

What replaces it is already in the file at framing advice item 2: the certified
M22 and M23 sentences, written separately, with no point value named and no
sentence asserting what the two of them jointly license.

### Standing note for this file

`references/MEASUREMENT-LIT.md` is a CURRENT surface for
`code/13_withdrawal_sweep.py`. Drafting advice written into it is read by the
sweep exactly as manuscript text is, and rightly so, since advice that names a
withdrawn quantity is how a withdrawn quantity gets back into a draft. Any
future advice added here must be checked against the `withdrawal_target_list`
field of `results/measurement_final.json` before it is written.
