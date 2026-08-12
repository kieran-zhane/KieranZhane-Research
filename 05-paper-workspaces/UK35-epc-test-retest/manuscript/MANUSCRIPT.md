# Dated, Not Fixed: Specification, Time and Sampling Basis in the Repeat-Certificate Disagreement Rate of the England and Wales and French Energy Registers

Target journal: Energy Policy
Manuscript type: Research article (two-register measurement audit)
Status: Rebuilt after a protocol-v2 adversarial run and an envelope check over the derived specification space. Five of twelve registered claims were overturned, one weakened and one returned untestable; those claims are withdrawn by name in Section 6 and listed in `attacks/WITHDRAWN.txt`. All figures are produced by a deterministic seeded pipeline on the open England and Wales domestic EPC register and the French ADEME DPE open register.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Rental mandates in England and France and the recast European buildings directive treat the energy label as a fixed property of a dwelling. We ask what a repeat-certificate test-retest disagreement rate for that label actually is. On 207,217 characteristics-identical, within-method England and Wales pairs lodged 1 to 730 days apart the letter band differs on 31.47 per cent of pairs, and on 117,624 French pairs on 17.41 per cent. Neither figure is a property of its register. Evaluated over every cell of the specification space derived by machine from the pipeline's own source, the England and Wales rate runs from 22.3966 to 63.4738 per cent across 240 cells and the French rate from 12.1637 to 63.4006 per cent across 270 cells, with the winning cell printed beside each extreme. The rate is also dated: standardised to a fixed composition it rises 0.2983 percentage points per calendar month in England and Wales while France is a null, and one month understates month-to-month variation by a factor of at least 6.3626. What is stable is where the disagreement lands. It is one band deep on 86.83 per cent of disagreements, it is not marginally homogeneous, and the C to D line, where the proposed private-rented band C standard would sit, is the most exposed of the six adjacent-band boundaries at 14.32 per cent.

## 1 Introduction

The domestic energy performance certificate is a single letter, A to G, and a growing body of law treats that letter as a stable characteristic of the building it describes. In England and Wales the Minimum Energy Efficiency Standards prohibit the grant of a new tenancy on a privately rented dwelling below band E [1], and the government has consulted on raising the privately rented floor to band C by 2030 [2]. In France the loi Climat et Résilience withdraws the right to let a dwelling classified G from January 2025, F from 2028 and E from 2034 [3]. Across the European Union the recast Energy Performance of Buildings Directive sets stock-wide trajectories keyed to the certificate distribution [4]. Beyond regulation, the certificate has become a financial input: energy-efficient mortgage products price or condition lending on the letter band [5]. Each mechanism assumes that the band is a property of the dwelling rather than of the assessment.

The certificate is the output of a measurement instrument, and every measurement instrument has a test-retest error. The natural experiment that reveals it is already in the national registers: dwellings certified more than once. A dwelling recertified within a short window with no recorded change to its fabric, heating or floor area should receive the same band twice.

That design has been run before. Crawley and colleagues took the 1.6 million England and Wales dwellings holding exactly two certificates and reported that 48 per cent keep the same band while 33 per cent move up and 19 per cent move down, identified a noise scale from the downward tail, and translated the result into threshold-crossing probabilities framed against the minimum-standard regime [6]. Hardy and Glew catalogued field errors in the same database from single certificates checked against consistency rules [7]. A United Kingdom mystery-shopper study bought four assessments each of 29 dwellings and found almost two thirds varying by at least two bands [8]. For France the state audit institution reviewed the diagnostic de performance énergétique in June 2025, judged the instrument immature and unreliable, and attributed divergence between diagnosticians to an imprecise method and limited time on site, without quantifying that divergence and without analysing the national register [9]. At European level a cross-testing exercise applied member states' methods to 147 recruited buildings across ten member states and found that different methods and assessors return markedly different results [10].

What none of that work asks, and what this paper asks, is a prior question: what kind of object is a repeat-certificate disagreement rate at all? Our own answer, on two registers, is that it is not a number. It is a number-per-specification, a number-per-date and a number-per-sampling-basis, and each of those three dependencies is large enough to swamp any cross-register or cross-study comparison built on a single figure. That is not a nihilistic conclusion. It has a constructive half, because one feature of the disagreement is stable across all three dependencies: it is one band deep, it is directional, and it concentrates on the band boundary where the newest and most consequential English mandate would sit.

The contribution is therefore four things, stated narrowly. First, we evaluate the England and Wales and French disagreement rates over every cell of the specification space derived by machine from the analysis code, rather than over a one-at-a-time sweep from a chosen base cell, and we publish the true extremes with the machine descriptor of the cell that produced each. Second, we show that the England and Wales rate is non-stationary under direct standardisation to a fixed composition, and that France under the identical procedure is a null, so the trend is a property of one register and not of the method. Third, we quantify how much of a single window's uncertainty a binomial interval omits. Fourth, we report what survives all of that: a one-band, marginally inhomogeneous disagreement structure whose largest adjacent-band exposure is the C to D line. Alongside these we record one register-curation finding, that the French open register's own replacement key resolves for none of the certificates it names.

This is an internal-consistency audit of the instrument, label against label on the same dwelling. It makes no metered-consumption claim and no causal claim.

## 2 Related work and position

The closest prior on data and construction is Crawley and colleagues [6], and an accurate statement of what they achieved is the precondition for stating what is left. They identified the repeat-certificate population in the open England and Wales register, eight times the size of this study's headline population, used the observed disagreement to fit a measurement-error model, and reported that 24 per cent of band D dwellings may be rated band C, framed explicitly against the letting bans. Their raw same-band share of 48 per cent is directly comparable to the raw same-band rate of 48.5 per cent on our unrestricted England and Wales repeat pairs, and the two agree closely. The identification, the monotonicity argument that renovation cannot worsen a rating, and the translation to the D to C line are all theirs, and this paper claims none of them. What they state they could not do is identify upgrades reliably on an individual dwelling basis, because the fabric and heating fields carry the same error as the ratings. We impose the per-dwelling restriction they set aside, and we report below that it does not do what a renovation filter is supposed to do, which is a negative result about the restriction rather than a correction to their model.

Two literatures already carry the words cross-country and certificate variation. Semple and Jenkins compare assessment across six European Union countries including the United Kingdom and France and catalogue thirteen distinct methods for existing residential property [11]. The crossCERT project cross-tested certification empirically on the same recruited buildings [10]. Both are cross-method exercises on recruited buildings; neither is drawn from the certificates the registers publish, and this paper makes no claim to a first cross-country reliability measurement.

Three further strands bear directly on the reading. Yuan and Choudhary compared original against renewed certificates for the same non-domestic buildings in England and Wales and found unchanged buildings rated about ten points better on renewal [12]. Heidenthaler, Leeb and Löffler read the same class of unexplained certificate movement in the opposite direction, using Austrian certificates to recover unreported renovation [13]. Their reading states the tension at the centre of this design honestly: movement in certificate records without a works trace can be read as renovation signal or as instrument noise, and no design that observes only certificates separates them cleanly. Collins and Curtis document bunching of Irish certificates on the favourable side of band thresholds and note that threshold-targeted retrofit and assessor input manipulation cannot be separated with certificate data alone [14]. We return to that alternative reading in Section 7.

Finally, the policy conclusion that statutory thresholds sit on a noisy instrument is not new as an argument. Organ examined whether the certificate is a suitable foundation for the United Kingdom private-rented minimum standard and concluded that it is not [15]. That paper argues from the methodology literature; this one measures a quantity the argument needs. The United Kingdom government accuracy programme compares modelled against monitored energy use [16], and a wider literature compares certificates against actual consumption [17]. Both answer whether the model predicts energy use. This design answers whether the instrument reproduces itself, and the two are complementary.

The statistical apparatus is standard. Interval estimation uses the Wilson score interval [18]. Post-stratification weights carry uncertainty through the Kish effective sample size [19]. Agreement beyond chance is Cohen's kappa [20] with the weighted extension [21]; the Landis and Koch adjectival benchmarks were calibrated for the unweighted coefficient and are applied only to it [22], and Gwet's prevalence-robust coefficient is reported alongside because kappa is depressed under skewed marginals [23]. Marginal structure is tested with Bowker's test of symmetry [24] and the Stuart-Maxwell test of marginal homogeneity [25, 26]. Trend inference uses Newey-West heteroskedasticity and autocorrelation consistent standard errors [27]. Stratified risk ratios are pooled by Mantel-Haenszel [28] with the Robins, Breslow and Greenland variance [29].

## 3 Data

Table 1 records the provenance of both registers.

Table 1. Data provenance. Rows read are the certificate rows present in each source at retrieval.

| register | source and dataset | licence | access | rows read |
|---|---|---|---|---:|
| England and Wales | MHCLG Energy Performance of Buildings Data, domestic certificates 2012 to 2026 [30] | Open Government Licence | bulk, read in place on disk | 23,568,263 |
| France | ADEME dpe03existant, DPE logements existants depuis juillet 2021 [31] | Licence Ouverte / Etalab 2.0 | open API, no registration | 3,857,497 |

The England and Wales register holds 23,568,263 domestic certificate rows, of which 23,263,265 carry a valid numeric UPRN and 23,116,262 remain after exact-duplicate removal, over 17,926,902 distinct dwellings. The dwelling key is the UPRN, present on 98.71 per cent of rows. Consecutive certificates on the same UPRN form a pair; the build yields 5,283,737 consecutive same-UPRN pairs, of which 1,763,705 are 1 to 730 days apart.

The French register is retrieved exhaustively per department from the ADEME open interface. A subset rule, Base Adresse Nationale department code lexicographically at or below 33, was fixed before any pair statistic was computed; it selects 34 departments and 3,857,497 rows, each department file carrying a recorded sha256 digest. France publishes no usable replacement linkage in the open data, for the reason established in Section 5.6, so pairing rests on the national address key. A maison address identifies one dwelling and pairs cleanly; an appartement is disambiguated by its normalised dwelling-level address supplement, and 10,181 appartement pairs whose recorded floor numbers conflict are excluded as key conflicts. The build yields 555,551 consecutive same-key pairs, of which 294,539 are 1 to 730 days apart.

The two registers publish different certificate fields, so their restrictions are not equivalent and their levels are not compared. England and Wales publishes recorded built form, property type, total floor area, and descriptions of main heating, walls, roof and windows. France publishes habitable surface, construction period, main-heating energy carrier, a main-heating generator type that is null for 77.6 per cent of rows in the analysed subset, and a calculation release identifier running 1.0 to 2.6; it publishes no walls, roof or windows description, so the French restriction is structurally weaker. Neither register publishes the many further calculation inputs the rating engine uses, whether the reduced-data procedure in England and Wales [32] or the French method.

## 4 Method

### 4.1 The statistic

For a set of $N$ pairs indexed by $p$, with letter bands $b_{p,1}$ and $b_{p,2}$ on the first and second certificate mapped to integers $1$ (A) to $7$ (G), the disagreement rate is

$$ d = \frac{1}{N} \sum_{p=1}^{N} \mathbf{1}\!\left[\, b_{p,1} \neq b_{p,2} \,\right] , $$

and the directional shares $s_A$ and $s_G$ are the shares moving to a better and to a worse band respectively. The paper's base cell holds the interval at 1 to 730 days, requires the same calculation era and report type, requires the recorded characteristics to match strictly, imposes no transaction-type restriction and applies no reweighting. Every rate carries a Wilson score 95 per cent interval [18]; post-stratification to the register band distribution carries its uncertainty through the Kish effective sample size [19].

### 4.2 Adjacent-band exposure

A mandate boundary $\tau$ partitions the seven bands into a passing and a failing set, and the flip share is the fraction of pairs whose mandate status changes,

$$ f_\tau = \frac{1}{N} \sum_{p=1}^{N} \mathbf{1}\!\left[\, \pi_\tau(b_{p,1}) \neq \pi_\tau(b_{p,2}) \,\right], $$

where $\pi_\tau(b) = 1$ if band $b$ passes boundary $\tau$. There are six adjacent-band boundaries on a seven-band scale, and we compute the flip share at all six rather than only at the two the English regulations use, because a boundary that is exposed only because the band below it is modal is a fact about the stock and not about the mandate. The excess exposure of the largest boundary is

$$ E = f_{\max} \Big/ \left( \tfrac{1}{5} \textstyle\sum_{\tau \neq \max} f_\tau \right), $$

the largest flip share over the mean of the other five, reported unweighted and after reweighting the pair population to the register band distribution.

### 4.3 Marginal structure

The directional structure of disagreement is tested rather than eyeballed, with the Bowker test of symmetry on the seven-by-seven count matrix,

$$ \chi^2_B = \sum_{i<j} \frac{(O_{ij} - O_{ji})^2}{O_{ij} + O_{ji}}, $$

and the Stuart-Maxwell test of marginal homogeneity, a quadratic form in the vector of marginal band-share differences on $k-1$ degrees of freedom [25, 26]. Both require an ordering of the two certificates within a pair that is not a function of the measured outcome. The pair builders sort on lodgement day, then survey day, then band, so where both dates tie the band decides the order and every disagreement in that stratum is recorded as a move in one direction by construction. For the marginal tests the ordering is therefore rebuilt on a deterministic hash of the certificate identifier and the population restricted to pairs with a strictly positive inspection-date gap. The control that randomises certificate order within the pair is reported beside the result.

### 4.4 The dated rate

A monthly rate computed on raw pairs mixes a change in the instrument with a change in who gets recertified. The monthly series is therefore directly standardised to the pooled distribution of first band by property type by gap band by transaction group, 967 cells in England and Wales and 42 in France, and a month enters only if the cells present in it cover at least 80 per cent of the pooled mass. The slope is fitted on the calendar month index, so months dropped by the coverage floor leave a real gap, with Newey-West lag-12 standard errors [27].

### 4.5 What one window is worth

Writing $p_m$ for the rate in month $m$ and $n_m$ for its pair count, the variance of the monthly series splits into the binomial component a single window's Wilson interval carries and the between-month component it does not,

$$ \operatorname{Var}(p_m) = \underbrace{\mathbb{E}\!\left[\frac{p_m(1-p_m)}{n_m}\right]}_{\text{within month}} + \underbrace{\sigma^2_{\text{between}}}_{\text{month to month}} . $$

Because the ratio of the two depends on how many months are admitted and on whether the series is detrended first, it is computed over a grid of five minimum-pairs filters crossed with raw and detrended series, and the minimum over that grid is what is reported. The between-month standard deviation, not the ratio, is the transportable quantity, because the ratio depends on the monthly sample sizes.

### 4.6 The envelope over the specification space

A robustness range assembled by varying one dimension at a time from a base cell is a star, not a bound. On a product of dimensions $D_1, \dots, D_k$ a star touches $1 + \sum_d (|D_d| - 1)$ cells out of $\prod_d |D_d|$, which for the spaces below is 13 of 240 and 14 of 270, or roughly one cell in twenty. We therefore derive the product space by machine from the pipeline's own source with the programme's shared tool, evaluate the disagreement rate on every admissible cell, and publish the true minimum and maximum with the machine descriptor of the cell that produced each. The tool refuses a hand-written list of levels; the four factorial loops in the pipeline resolve to runtime boolean masks rather than literals, so the levels are read instead by the paper's own abstract-syntax-tree extractor over the same files and are flagged runtime-derived. The five interval windows are those the enumerator finds named anywhere in the analysis code: 1 to 730, 1 to 365, 1 to 90, 91 to 365 and 366 to 730 days. No combination of these levels is impossible, so no cell is excluded; the pipeline's own defensibility floors, a Kish effective $n$ of at least 200 and at least 90 per cent of register mass covered, are applied afterwards and reported separately. The procedure and its limitations are recorded in full in `attacks/ENVELOPE-CHECK.md`.

### 4.7 Determinism

The pipeline is deterministic with a fixed seed of zero. The England and Wales build was re-run end to end and reproduced its results file identically apart from runtime, every raw French department file carries a recorded sha256 digest, and the analysis scripts are pure functions of the processed panel files. No tie-break in any sort key used for a directional statistic is a function of the measured outcome, which is why Section 4.3 rebuilds the ordering on a certificate hash.

## 5 Results

### 5.1 The rate at the base cell, and the envelope over the space

Table 2 reports the base cell in both registers.

Table 2. The disagreement rate at the paper's base cell: characteristics-identical, within-method repeat pairs lodged 1 to 730 days apart, on the accumulated stock. Towards A is the share moving to a better band, towards G the share moving to a worse band.

| register | pairs | dwellings | disagree | 95% CI | towards A | towards G |
|---|---:|---:|---:|---|---:|---:|
| England and Wales | 207,217 | 198,119 | 31.47% | 31.27 to 31.67 | 27.99% | 3.48% |
| France | 117,624 | 91,136 | 17.41% | 17.20 to 17.63 | 14.15% | 3.26% |

Those two numbers are the paper's own cell, and they are not the register's rate. Table 3 gives the envelope over the derived product space.

Table 3. The disagreement rate over every cell of the specification space derived from the pipeline's own source. The winning cell is the machine descriptor of the specification that produced each extreme. The star is the one-at-a-time sweep through the base cell of Table 2, which is the shape a conventional robustness section reports.

| register | cells | base cell | star range | true range |
|---|---:|---:|---|---|
| England and Wales | 240 | 31.4699% | 24.0544 to 50.5849% | 22.3966 to 63.4738% |
| France | 270 | 17.4123% | 13.9905 to 37.4706% | 12.1637 to 63.4006% |

In England and Wales the true minimum is 22.3966 per cent, at the cell `interval_1_90d; fabric_strict; rental_second_cert_only; reweight_band`, that is, the 1 to 90 day window with a strict fabric match on rental second certificates reweighted by band, on 24,983 pairs at a Kish effective $n$ of 18,463. The true maximum is 63.4738 per cent, at `interval_366_730d; no_characteristics_match; marketed_sale_second_cert_only; unweighted`, the 366 to 730 day window with no characteristics match on marketed sale second certificates, unweighted, on 73,936 pairs. In France the true minimum is 12.1637 per cent, at `interval_1_90d; characteristics_plus_same_version; appartement_only; unweighted`, the 1 to 90 day window with characteristics plus an identical calculation release on the appartement key alone, unweighted, on 70,760 pairs; the true maximum is 63.4006 per cent, at `interval_366_730d; no_characteristics_match; maison_only; unweighted`, the 366 to 730 day window with no characteristics match on the maison key alone, unweighted, on 18,085 pairs. Every one of the 240 England and Wales cells and 196 of the 270 French cells clear the pipeline's own defensibility floors, and the floored extremes are the same four numbers at the same four cells, so the floors bind on nothing here.

Two things follow. The star misses both ends in both registers, by 1.6578 and 12.8889 percentage points in England and Wales and by 1.8269 and 25.9300 in France, which is the defect this exercise exists to measure and it is present as expected. And the width of the true range, 41 points in England and Wales and 51 in France, is larger than any difference this literature has ever reported between registers, methods or countries. A disagreement rate quoted without its cell is not a measurement of a register; it is a measurement of a choice.

### 5.2 Where the disagreement lands: one band, and the C to D line

Against that, the shape of the disagreement is stable. On the base-cell England and Wales population the flip share at each of the six adjacent-band boundaries is reported in Table 4.

Table 4. Adjacent-band exposure on the 207,217 base-cell England and Wales pairs. The flip share is the fraction of pairs whose two certificates fall on opposite sides of that boundary, unweighted, with Wilson 95 per cent intervals.

| boundary | flip share | 95% CI | mandate at this line |
|---|---:|---|---|
| C to D | 14.32% | 14.17 to 14.47 | proposed private-rented band C, 2030 |
| D to E | 11.79% | 11.66 to 11.93 | none |
| E to F | 3.92% | 3.83 to 4.00 | minimum standard band E, in force |
| B to C | 3.90% | 3.82 to 3.99 | none |
| A to B | 0.92% | 0.88 to 0.96 | none |
| F to G | 0.49% | 0.46 to 0.52 | none |

The C to D line is the most exposed of the six, and it is not merely the largest by a hair: its excess exposure, the C to D share over the mean of the other five, is 3.4070 unweighted. Reweighting the pair population to the register band distribution raises it to 4.2874, so the ranking is not an artefact of who gets recertified. This is the boundary at which the proposed English private-rented standard would sit.

### 5.3 The disagreement is one band deep and directional

Rebuilding the pair ordering on the certificate hash and restricting to the 106,718 pairs with a strictly positive inspection-date gap, 86.83 per cent of all disagreements are exactly one band. The transition matrix is strongly asymmetric: 15,300 pairs move from D up to C against 1,117 moving from C down to D, a ratio of 13.6974. Marginal homogeneity is rejected decisively, with a Stuart-Maxwell statistic of 29,401.87 on 6 degrees of freedom at $p$ below $10^{-16}$, and the Bowker test of symmetry gives 31,186.51 on 20 degrees of freedom. The control that randomises certificate order within the pair returns a Stuart-Maxwell $p$ of 0.8459 and a D to C over C to D ratio of 0.9873, so the asymmetry is a property of the process and not of the sort key. Figure 1 shows the matrix and the boundary profile together.

![Figure 1](../figures/Figure_1_transition.png)

Figure 1. The England and Wales band disagreement is one band deep and lands on the mandate boundary. Panel A: the row-normalised seven-by-seven band-transition matrix on the 106,718 hash-ordered pairs with a strictly positive inspection-date gap; each cell is the percentage of that first-certificate-band row landing in each second-certificate band, and the dashed lines mark the C to D line at which the proposed private-rented band C standard would sit. Of all disagreements 86.83 per cent are exactly one band, and 15,300 pairs move from D up to C against 1,117 from C down to D. Panel B: the flip share at each of the six adjacent-band boundaries on the 207,217 base-cell pairs, unweighted, with Wilson 95 per cent intervals; C to D is the largest at 14.32 per cent, with an excess exposure over the mean of the other five of 3.4070. Every value is computed by the deterministic pipeline from the released matrices.

The high weighted agreement usually quoted as reassurance about certificate reliability is the same fact seen from the other side. On the base-cell population the unweighted Cohen kappa is 0.574 in England and Wales and 0.757 in France, the quadratic-weighted coefficient 0.822 and 0.891, and Gwet's prevalence-robust AC1 0.641 and 0.802. Chance-corrected agreement is high on the ordered scale precisely because almost all disagreement is a single band, and a single-band wobble is exactly what crosses a statutory line. We report the coefficients as that paradox and attach no adjectival benchmark to the weighted ones.

### 5.4 The rate is dated

Direct standardisation to a fixed composition, on 967 cells, admits 28 of the 171 England and Wales months at the 80 per cent coverage floor, the median month covering 73.4 per cent. On those 28 months the standardised rate rises by 0.2983 percentage points per calendar month, with a Newey-West lag-12 interval of 0.2670 to 0.3297. The identical procedure applied to France admits 61 of 61 months on 42 cells and returns 0.0988 percentage points per month with an interval of -0.0038 to 0.2015, which does not exclude zero. The procedure therefore does not manufacture a trend where none exists, and the England and Wales trend is a property of that register.

Two qualifications belong beside the slope rather than in a footnote. The coverage floor is punitive and the 28 admitted months are not contiguous, which is why the regression is on the calendar month index and not on position; fitting on position would inflate the slope substantially. And a slope estimated on 28 of 171 months is a statement about the months that clear a composition-coverage test, not about every month in the register. What the result licenses is narrow and sufficient: a pooled England and Wales reliability figure computed over fourteen years is a dated object, and quoting one without its date is quoting the average of a moving quantity.

### 5.5 What a single window is worth

Over the ten-cell grid of five minimum-pairs filters crossed with raw and detrended series, the ratio of the between-month standard deviation to the mean within-month standard deviation reaches its minimum at 6.3626, on the unfiltered detrended series, where the between-month standard deviation is 10.10 percentage points against a mean within-month standard deviation of 1.59. On the unfiltered raw series the ratio is 7.2384, and it rises to 10.3332 at a filter of 1,000 pairs a month. The minimum over the grid is what is quoted, so no filter choice is favourable.

The consequence is arithmetic and unavoidable. A disagreement rate computed on one month of arrivals, and reported with the Wilson interval that month's own pair count supports, understates the uncertainty about its register by a factor of at least 6.3626 in the standard deviation. Single-window certificate reliability estimates, including the many that a register with a short retention window is the only kind able to produce, should be read as fixing a magnitude and not as estimating a rate.

### 5.6 The instrument break, and the arm that does not clear

The two registers changed their calculation methods during the observation period, England and Wales with the RdSAP 10 revision in force from mid-2025 [32] and France with the July 2024 small-dwelling adjustment. Pairs straddling a method break might be expected to disagree more, and the crude contrast in France is large: 2.0006 on 127,898 characteristics-identical pairs of which 10,274 are cross-era. That contrast survives calendar restriction and stratification. On the 47,745 calendar-restricted French pairs the pooled Mantel-Haenszel risk ratio is 1.1569 with a Robins, Breslow and Greenland interval of 1.1180 to 1.1971, which clears 1.

The England and Wales arm does not. The crude cross-era contrast is 0.9991 on 222,029 pairs, and on the 89,708 calendar-restricted pairs the pooled Mantel-Haenszel risk ratio is 1.0233 with an interval of 0.9918 to 1.0557, which does not clear 1. One register clears and one does not, so the claim that method breaks disrupt the label in both registers is reported here as halved rather than as established. The reason is worth recording, because it is a composition effect rather than a null: the exposure pools all three England and Wales era boundaries, and when it is restricted to the single boundary the claim actually names, RdSAP 10 on 2025-06-15, the 1,441 crossing pairs against 207,217 within-era pairs give a calendar-restricted risk ratio of 1.1019 with a lower bound of 1.0430. That figure is recorded as a diagnostic and is not the registered test, so the verdict stands at halved.

### 5.7 The French register purges its own linkage

The French register publishes a field naming the certificate that a given certificate replaces. It is populated on 9.1 per cent of national rows, and in the open data it links none of them. Of 13,797 non-empty replacement keys normalised and joined against 4,006,193 normalised certificate numbers, 3,857,497 of them distinct, zero resolve. One hundred replacement keys drawn at seed zero and probed against the live ADEME lines interface resolve zero times in dpe03existant and zero in the national dpe-france dataset. The control that runs 100 certificate numbers known to be present through the identical path resolves all 100 in the join and all 100 at the interface, so the join machinery and the probe both work.

The open French register therefore deletes exactly the certificates that would allow it to be audited against itself, while retaining the pointer to them. Any external audit of French certificate reliability must fall back on the address key, as this paper does, with all the coarseness that implies for flats.

## 6 What this paper withdraws

An adversarial run under the programme's protocol registered twelve claims and wrote one attack per claim, each with a falsification condition fixed as a number before any statistic was computed, and each with a claim-false and a claim-true control built and run first. Eleven of the twelve attacks passed that two-sided admissibility gate. Five claims were overturned, one weakened, five survived and one was returned untestable because the attack written for it had its own application as its claim-true control. The claims that did not survive are withdrawn here by name, they are withdrawn from the abstract as well as from the body, and they are listed as literal strings in `attacks/WITHDRAWN.txt` so that the withdrawal can be swept mechanically across the whole repository.

This paper no longer claims that crossing an instrument release boundary multiplies the probability that the letter moves on an unchanged dwelling: on 1,108 Dutch characteristics-identical pairs the large crude contrast does not survive stratification on gap band by building type by first band, giving a pooled Mantel-Haenszel risk ratio of 1.1107 with an interval of 0.8570 to 1.4393. With it goes the entire Netherlands leg, whose level was in any case withdrawn before testing: 443 pairs in 169 postcode clusters at an intra-cluster correlation of 0.776, with 31.4 per cent of the mass in two bulk recertification events, support no level on any scale.

It no longer claims that the characteristics-identical restriction is a renovation filter, or that the restricted rate is an upper bound on assessor-and-input instability. Applied to zero-elapsed-time pairs, where accumulated renovation is impossible by construction, the restriction cuts the England and Wales rate by a relative 0.5130 against 0.3787 on the short-interval population, a ratio of 1.3545 with a bootstrap interval of 1.2844 to 1.4249. More than the whole restriction effect reproduces where renovation cannot have occurred, in England and Wales as it already did in France. The restriction conditions on two assessors having concorded about the published fields, which is a different thing from the dwelling being unchanged, and the base-cell rate is reported here as a description of that population and not as a bound on anything.

It no longer claims a least favourable defensible cut. Every figure the earlier draft published under that name sat above the enumerated minimum, by between 1.02 and 6.45 percentage points across the five register and basis combinations it reported.

The envelope over the derived specification space in Section 5.1 replaces the concept: the true England and Wales minimum is 22.3966 per cent and the true maximum 63.4738 per cent, each published with the winning cell that produced it.

It no longer claims that Scotland's published extract is structurally free of repeat dwellings. The two keys the publisher uses find 9 and 10 repeat dwellings in 40 quarterly extracts, but a constructed normalised-address and postcode key finds 2,635 on 1,497,656 keys, 1.7594 per 1,000, so about 0.18 per cent of address keys carry more than one certificate and the published keys do not find them. The Scottish comparison is withdrawn along with the four-register register-design framing built on it.

It no longer claims that neither open register publishes an assessor or scheme identifier. Profiling all 93 England and Wales columns and all seventeen French columns held on disk against a pre-written flag rule returns twelve flagged columns, and every one of them is an address line, a place name or a fabric or heating description. What that establishes is that the profile rule is not specific enough to license an absence claim, not that an identifier exists. The assessor decomposition is therefore not attempted here and is not asserted to be unidentifiable either.

Finally, three quantities are withdrawn that were never tested by an attack that could fail: the symmetric-noise doubling of the worsening share and the three floors that rested on it; every matched one-month-inflow level and every cross-register ordering or level comparison; and the design effect quoted as a headline number, which Section 5.5 replaces with the between-month standard deviation and a minimum over the filter grid.

## 7 Discussion

The policy-relevant object in this paper is not a reliability score. It is the observation that the noise in the label concentrates on the line a mandate draws, and that the size of the noise cannot be quoted without saying which specification, which date and which sampling basis produced it.

Take the specification dependence first. A regulator or a lender who reads that certificate disagreement is about a third of repeats, and then reads a second study reporting a fifth, has no way of telling whether the two registers differ or whether the two authors made different defensible choices. Table 3 puts a number on that ambiguity: within one register and one estimand, defensible choices span 41 percentage points in England and Wales and 51 in France. Both of the published figures in that comparison would lie inside either register's range. The remedy is cheap and mechanical: derive the space from the analysis code, evaluate the statistic on every cell, and print the winning cell beside every extreme. Nothing in this paper's own pipeline had to be rewritten to do it.

The date dependence has a sharper policy edge. If the England and Wales standardised rate is rising at 0.2983 percentage points a month on the months that clear the coverage test, then a reliability figure estimated from a decade of pairs describes a register that no longer exists, and it describes it optimistically. The recast directive requires member states to rescale their certificate scales later this decade [4], which will move the band boundaries themselves; a reliability estimate that is neither dated nor re-estimated after the rescaling will describe an instrument that has been replaced.

What survives all three dependencies is where the disagreement falls. It is one band deep on 86.83 per cent of disagreements, it is directional at 13.6974 to 1 across the D and C rows, and the C to D boundary is the most exposed of the six adjacent-band lines by a factor of 3.4070 over the mean of the others. That combination is exactly the awkward one for policy. High weighted agreement, which is what a reliability coefficient reports, is a consequence of the disagreement being shallow; but a shallow disagreement is precisely the one that crosses an adjacent boundary. A mandate placed at the C to D line therefore inherits the most exposed boundary in the register, and a green-mortgage product that prices or gates lending at the same line inherits it too. Neither result depends on attributing the movement to any particular mechanism.

That attribution is where this paper is most exposed and should say so. Collins and Curtis document bunching on the favourable side of thresholds and cannot separate threshold-targeted retrofit from assessor input manipulation with certificate data alone [14]; Heidenthaler and colleagues read unexplained certificate movement as unreported renovation [13]. Our own placebo result in Section 6 removes the defence we had against both readings, because the characteristics restriction reproduces its whole effect where renovation is impossible. We therefore make no claim about how much of the movement is renovation, how much is targeting and how much is instrument noise. Two things are unaffected by that gap. The exposure at a boundary is a fact about what a mandate would do with two competent assessments of the same dwelling, whatever produced the difference between them. And under a bunching reading the upward crossings would be inflated and the downward suppressed, which makes the directional asymmetry easier, not harder, to explain.

One register-design conclusion follows directly from the French replacement-key finding of Section 5.7, where 13,797 replacement keys resolve against no certificate in the open register, and it is narrow enough to be actionable. England and Wales retains superseded certificates under a stable dwelling identifier, so anyone can audit its instrument at no additional cost, which is how this paper exists. France retains the pointer to superseded certificates and deletes the certificates, so its own linkage field resolves for none of the 13,797 keys tested. Retaining what the pointer points at costs a publisher very little and is the difference between a register that can be audited from outside and one that cannot.

## 8 Conclusion

The energy label is the output of a measurement instrument and it has a test-retest error, but that error is not one number. On the England and Wales register the disagreement rate at this paper's own base cell is 31.47 per cent, and over the 240-cell specification space derived from the analysis code it runs from 22.3966 to 63.4738 per cent; on the French register the base cell is 17.41 per cent and the 270-cell space runs from 12.1637 to 63.4006 per cent. It is also moving, at 0.2983 standardised percentage points a month in England and Wales against a French null, and a single month's binomial interval understates month-to-month variation by at least a factor of 6.3626.

Three practices follow for anyone quoting a certificate reliability figure, including us. Print the specification cell beside the number, derived from the code rather than chosen. Date the number. And never let a single window's nominal interval stand for uncertainty about a register.

What the measurement does establish, and what a mandate designer should take from it, is the shape rather than the size. Disagreement between two assessments of an unchanged dwelling is one band deep on 86.83 per cent of disagreements, it runs 13.6974 to 1 in favour of improvement across the D and C rows, and it is most concentrated at the C to D line, at 14.32 per cent of pairs and an excess exposure of 3.4070 over the mean of the other five boundaries. The proposed private-rented band C standard would award or withhold the legal right to let at exactly that line.

## 9 Data availability and replication

Both registers are public. The England and Wales domestic certificates are published in bulk by MHCLG under the Open Government Licence [30] and are read in place. The French dpe03existant register is published by ADEME under Licence Ouverte / Etalab 2.0 [31] and is retrieved exhaustively per department through the open interface with no registration; every department file carries a recorded sha256 digest. The analysis code, the results files behind every table, the data manifest, the attack register with its run record, and the envelope check with its machine output are held in the project repository. The envelope is reproduced by a single script that derives the specification space from the analysis source and writes both spaces, their dismissed constructs and their per-cell values to a machine-readable file.

## References

[1] The Energy Efficiency (Private Rented Property) (England and Wales) Regulations 2015, SI 2015/962. UK Statutory Instruments. https://www.legislation.gov.uk/uksi/2015/962

[2] Department for Energy Security and Net Zero (2025). Improving the energy performance of privately rented homes: 2025 update (consultation and government response). GOV.UK. https://www.gov.uk/government/consultations/improving-the-energy-performance-of-privately-rented-homes-2025-update

[3] République Française (2021). LOI n° 2021-1104 du 22 août 2021 portant lutte contre le dérèglement climatique et renforcement de la résilience face à ses effets. JORF n°0196 du 24 août 2021. https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000043956924

[4] Directive (EU) 2024/1275 of the European Parliament and of the Council of 24 April 2024 on the energy performance of buildings (recast). Official Journal of the European Union, L series, 2024/1275, 8 May 2024. http://data.europa.eu/eli/dir/2024/1275/oj

[5] European Mortgage Federation and European Covered Bond Council (2023). Energy Efficient Mortgages Initiative (EEMI). Brussels. https://energyefficientmortgages.eu

[6] Crawley, J., Biddulph, P., Northrop, P. J., Wingfield, J., Oreszczyn, T., and Elwell, C. (2019). Quantifying the Measurement Error on England and Wales EPC Ratings. Energies, 12(18), 3523. DOI 10.3390/en12183523.

[7] Hardy, A., and Glew, D. (2019). An analysis of errors in the Energy Performance Certificate database. Energy Policy, 129, 1168-1178. DOI 10.1016/j.enpol.2019.03.022.

[8] Jenkins, D., Simpson, S., and Peacock, A. (2017). Investigating the consistency and quality of EPC ratings and assessments. Energy, 138, 480-489. DOI 10.1016/j.energy.2017.07.105.

[9] Cour des comptes (2025). La mise en œuvre du diagnostic de performance énergétique. Paris, published 3 June 2025. https://www.ccomptes.fr/fr/publications/la-mise-en-oeuvre-du-diagnostic-de-performance-energetique

[10] crossCERT (2021-2024). Cross Assessment of Energy Certificates in Europe (Horizon 2020 project, Grant Agreement 101033778), Deliverable D2.4, EPC cross-testing procedure, and Deliverable D3.5, Sensitivity analysis of chosen input parameters on EPC outputs. https://www.crosscert.eu/our-solutions/deliverables

[11] Semple, S., and Jenkins, D. (2020). Variation of energy performance certificate assessments in the European Union. Energy Policy, 137, 111127. DOI 10.1016/j.enpol.2019.111127. (Available online 2019; volume dated 2020.)

[12] Yuan, M., and Choudhary, R. (2023). Energy Performance Certificate renewal: an analysis of reliability of simple non-domestic buildings' EPC ratings and pragmatic improving strategies in the UK. Energy Policy, 178, 113581. DOI 10.1016/j.enpol.2023.113581.

[13] Heidenthaler, D., Leeb, M., and Löffler, G. (2025). Bridging the renovation data gap: a novel method for estimating renovation activity and rates from energy performance certificates. Energy and Buildings, 353, 116892. DOI 10.1016/j.enbuild.2025.116892.

[14] Collins, M., and Curtis, J. (2018). Bunching of residential building energy performance certificates at threshold values. Applied Energy, 211, 662-676. DOI 10.1016/j.apenergy.2017.11.077.

[15] Organ, S. (2020). Minimum energy efficiency: is the energy performance certificate a suitable foundation? International Journal of Building Pathology and Adaptation, 39(4), 581-601. DOI 10.1108/IJBPA-03-2020-0016.

[16] Department for Energy Security and Net Zero (2026). Energy Performance Certificate (EPC) accuracy research. GOV.UK, published 26 May 2026, 218 pp. https://www.gov.uk/government/publications/energy-performance-certificate-epc-accuracy-research

[17] Cozza, S., Chambers, J., Deb, C., Scartezzini, J.-L., Schlüter, A., and Patel, M. K. (2020). Do energy performance certificates allow reliable predictions of actual energy consumption and savings? Learning from the Swiss national database. Energy and Buildings, 224, 110235. DOI 10.1016/j.enbuild.2020.110235.

[18] Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association, 22(158), 209-212. DOI 10.1080/01621459.1927.10502953.

[19] Kish, L. (1965). Survey Sampling. John Wiley and Sons, New York.

[20] Cohen, J. (1960). A coefficient of agreement for nominal scales. Educational and Psychological Measurement, 20(1), 37-46. DOI 10.1177/001316446002000104.

[21] Cohen, J. (1968). Weighted kappa: nominal scale agreement with provision for scaled disagreement or partial credit. Psychological Bulletin, 70(4), 213-220. DOI 10.1037/h0026256.

[22] Landis, J. R., and Koch, G. G. (1977). The measurement of observer agreement for categorical data. Biometrics, 33(1), 159-174. DOI 10.2307/2529310.

[23] Gwet, K. L. (2008). Computing inter-rater reliability and its variance in the presence of high agreement. British Journal of Mathematical and Statistical Psychology, 61(1), 29-48. DOI 10.1348/000711006X126600.

[24] Bowker, A. H. (1948). A test for symmetry in contingency tables. Journal of the American Statistical Association, 43(244), 572-574. DOI 10.1080/01621459.1948.10483284.

[25] Stuart, A. (1955). A test for homogeneity of the marginal distributions in a two-way classification. Biometrika, 42(3-4), 412-416. DOI 10.1093/biomet/42.3-4.412.

[26] Maxwell, A. E. (1970). Comparing the classification of subjects by two independent judges. British Journal of Psychiatry, 116(535), 651-655. DOI 10.1192/bjp.116.535.651.

[27] Newey, W. K., and West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. Econometrica, 55(3), 703-708. DOI 10.2307/1913610.

[28] Mantel, N., and Haenszel, W. (1959). Statistical aspects of the analysis of data from retrospective studies of disease. Journal of the National Cancer Institute, 22(4), 719-748. DOI 10.1093/jnci/22.4.719.

[29] Robins, J., Breslow, N., and Greenland, S. (1986). Estimators of the Mantel-Haenszel variance consistent in both sparse data and large-strata limiting models. Biometrics, 42(2), 311-323. DOI 10.2307/2531052.

[30] Ministry of Housing, Communities and Local Government (2026). Energy Performance of Buildings Data: England and Wales. Domestic certificates 2012 to 2026. Open Government Licence. https://get-energy-performance-data.communities.gov.uk/

[31] Agence de l'Environnement et de la Maîtrise de l'Énergie (2026). DPE logements existants (depuis juillet 2021), dataset dpe03existant. data.ademe.fr, Licence Ouverte / Etalab 2.0. https://data.ademe.fr/datasets/dpe03existant

[32] Building Research Establishment (2024-2025). RdSAP: Conventions (v11.4) for RdSAP 9.92, 9.93 and 9.94 (applicable from 1 July 2024) and RdSAP10 Specification (9 June 2025). On behalf of the government. https://bregroup.com/documents/d/bre-group/rdsap-conventions-11_4-from-01-jul-2024- ; https://bregroup.com/documents/d/bre-group/rdsap-10-specification-10-06-2025

## Appendix

### Appendix A. The restriction ladder

Table A1 reports the characteristics restriction ladder on short-interval pairs in both registers, with the disagreement rate and pair count at each rung. Within-method is the same calculation era and report type in England and Wales and the same side of the July 2024 adjustment in France. Coarse geometry adds built form, property type and floor area or surface; full fabric adds the heating and, in England and Wales, the walls, roof and windows descriptions. The ladder is reported as a description of what each restriction removes, and not as evidence that any rung filters renovation, for the reason given in Section 6.

Table A1. The characteristics restriction ladder, pairs lodged 1 to 730 days apart.

| rung | E&W n | E&W disagree | France n | France disagree |
|---|---:|---:|---:|---:|
| raw, 1 to 730 days | 1,763,705 | 51.47% | 294,539 | 39.89% |
| plus within-method | 1,441,662 | 50.59% | 252,246 | 37.47% |
| plus coarse geometry | 526,281 | 49.34% | 131,645 | 20.78% |
| plus full fabric (base cell) | 207,217 | 31.47% | 117,624 | 17.41% |

### Appendix B. The between-month variance grid

Table A2 reports the ten cells of Section 5.5 in full. The minimum ratio over the grid is what Section 5.5 quotes.

Table A2. Between-month and within-month variation in the England and Wales monthly disagreement rate, over five minimum-pairs filters crossed with raw and detrended series.

| minimum pairs a month | series | months | between-month sd (pp) | mean within-month sd (pp) | ratio |
|---:|---|---:|---:|---:|---:|
| 0 | raw | 171 | 11.49 | 1.59 | 7.2384 |
| 0 | detrended | 171 | 10.10 | 1.59 | 6.3626 |
| 200 | raw | 169 | 11.55 | 1.56 | 7.3903 |
| 200 | detrended | 169 | 10.15 | 1.56 | 6.4890 |
| 500 | raw | 144 | 12.02 | 1.44 | 8.3222 |
| 500 | detrended | 144 | 10.07 | 1.44 | 6.9693 |
| 1,000 | raw | 65 | 10.70 | 1.04 | 10.3332 |
| 1,000 | detrended | 65 | 9.94 | 1.04 | 9.5989 |

### Appendix C. The envelope, reproduction and limitations

The envelope of Section 5.1 is produced by a script that adds two analysis sources to the shared derivation tool, declares four dimensions per register, records a written reason for every varying construct in those sources that is not a dimension, and evaluates the disagreement rate on every cell of the product. Reproduction is checked before anything else: the machinery returns 31.4699 per cent on 207,217 England and Wales pairs and 17.4123 per cent on 117,624 French pairs at the base cell, which match the pipeline's own results files to the digit.

Three limitations of the derivation carry into every number in Table 3 and are restated here because they bound what the envelope establishes. A dimension varied outside the two audited files is invisible to the derivation. All four dimensions in both spaces are runtime-derived, because the pipeline's factorial loops resolve to boolean masks rather than to literals, so they are read by a separate abstract-syntax-tree pass over the same files. And the interval window is a continuous parameter of which only the five values the code names are enumerated. The derived space is therefore a lower bound on the true specification space, and the published range is a lower bound on the true range.
