# An Attrition Atlas for Three Connection-Queue Registers, and Why They Cannot Yet Be Compared
Target journal: Energy Policy (ladder: Utilities Policy, Energy Research and Social Science)
Manuscript type: Full-length research article
Status: Rebuilt 13 August 2026 after an adversarial verification pass and a derived-specification-space envelope check. Five claims were registered with falsification conditions fixed before the attacked values were computed. Two survived, two were overturned and one could not be tested. The overturned claims are withdrawn in the text at the point each was made, and the paper's frame has changed with them: an earlier draft argued that a cross-register attrition gradient was a commitment-stage effect, and this version argues that no cross-register attrition comparison is available from these registers at all.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Interconnection queue attrition is now a policy statistic in three jurisdictions, and the temptation to read one register against another is strong. This paper measures whether that reading is available and finds that it is not. In the United States register, the interconnection-agreement date is missing on 56.91 per cent of the 4,191 cohort rows in commercial operation, a class whose commitment status is known with certainty, and the failure runs from 0.0688 in MISO to 1.0000 in SPP. Correcting it within region moves the share of the 2000 to 2020 cohort carrying no agreement date from 0.8234 to 0.2959, so no statistic conditioned on that field is a population quantity. Great Britain's transmission register carries no exit status at all: a nine-term lexicon matches 0 of 11,801 project-snapshot rows across 10 string columns, so British attrition can only be a disappearance measure. Ireland's one cohort with recoverable per-project transitions has 28 projects, with a Wilson interval on its exit share of 0.1021 to 0.3954. The cross-register attrition ratio that any comparison would rest on runs from 0.0000 to 11.1750 across the 576 admissible specifications the pipeline's own source carries, and a one-at-a-time sensitivity star through the previously published cut reaches only 15 of them. The date-complete United States footprint is not itself a selection on withdrawal propensity, at a difference of 0.0076 in lifetime withdrawn share, and the definitional crosswalk released here is true of all three registers as delivered. What the paper contributes is an atlas, two released artefacts and a recording diagnostic that any future cross-jurisdiction comparison will have to clear before it starts.

Keywords: interconnection queue; connection queue reform; register quality; measurement error; specification space; comparative energy policy.

## 1 Introduction

Connection-queue attrition became a policy object in three jurisdictions within about three years. The Lawrence Berkeley National Laboratory Queued Up series made the United States figure famous: of the capacity that entered American interconnection queues, only a small share reaches commercial operation and most withdraws [1], [2]. Great Britain's Connections Reform programme, whose Gate 2 package Ofgem approved on 15 April 2025, rests on the premise that the queue contains entries that will not be built [3]. Ireland has run annual capped batches under the Enduring Connection Policy since 2020, a design chosen partly to stop speculative accumulation [4]. Each reform is argued from a number about how much of a queue leaves without connecting.

Those three numbers invite a comparison, and the comparison is the natural policy question: does queue design drive attrition? This paper set out to answer it and reports that it cannot be answered from these registers. That is the paper's result, and it is not a null finding about the world. It is a finding about the instruments.

Three obstacles are established here, each measured rather than asserted.

The first is a recording failure. The United States register's marker of commitment is the presence of an interconnection-agreement date. The register also carries a status field, and a project recorded as in commercial operation has necessarily executed an interconnection agreement. That gives a known-positive class against which the recording of the agreement date can be checked directly, and 56.91 per cent of those rows carry no agreement date. Any statistic that conditions on the agreement date, including every rate measured forward from it and every share of a commitment stratum, is therefore measured on a field that is missing more often than not among the cases we know should carry it. Section 5.1 gives the correction and its consequence, and every affected number in this paper is stated with that caveat beside it rather than in a limitations section at the back.

The second is an absent field. The British transmission-entry capacity register does not record exit. It records the projects contracted at each publication, and a project that leaves simply stops appearing. British attrition can therefore only be a disappearance measure, which is a looser instrument than the explicit exit flags the other two registers carry. Section 5.3 establishes this as a fact about the delivered files rather than as an impression: a nine-term exit lexicon applied to every string column of the consumed panel matches nothing.

The third is that the comparison, if made anyway, is a property of the analyst's cut rather than of the queues. Section 5.4 evaluates the cross-register attrition ratio over the full product space of specification choices that the pipeline's own source code carries. Over 576 admissible cells the ratio runs from 0.0000 to 11.1750. A ratio with that range does not support a claim in either direction, and the previously published reading of 1.6626 was one cell of it.

Two claims did survive adversarial attack and are made here. The restriction of the timed United States figures to the four regions where withdrawal dates are recorded is not itself a selection on withdrawal propensity, and the definitional crosswalk released with this paper is true of all three registers as delivered.

The contribution is therefore an atlas and two artefacts rather than an estimate. The atlas sets out what each register measures, at what stage of the connection journey it starts counting, and what its exit event means. The crosswalk and the institutional coding table are released so that the next study can align the three registers deliberately rather than by assumption. The recording diagnostic is offered as a precondition: a cross-jurisdiction attrition comparison built on the United States commitment flag has to clear it first, and none in the literature has.

One further framing statement belongs at the front. Queue design is endogenous to system stress and to what each register admits, and no within-register design variation with a control group exists in these data. Nothing in this paper is causal and nothing is offered as an estimate of a design effect.

## 2 Related work and position

The empirical literature on interconnection queues is overwhelmingly American and it is good. Gorman and co-authors assemble project-level observations across two datasets and document that connection times rose sharply over a decade and that projects triggering large network upgrades withdraw disproportionately [5]. The Queued Up series supplies the annual descriptive counts that made queue attrition a policy fact and is the source of the United States file used here [1], [2]. Johnston, Liu and Yang hand-collect thousands of engineering study documents and show that interconnection cost shocks drive withdrawal, using a structural model to evaluate reforms of the Order No. 2023 family [6]. Boff and Barrows give the institutional history against which the reform sequence is read [7].

The European literature is smaller and mostly prospective. Pollitt and co-authors analyse the British distribution connection queue with auction theory and propose a position-trading mechanism [8]. De Santi and co-authors study flexible connection agreements as a queue-management instrument in distribution networks [9]. McCallion asks whether a congestion-optimised queue would reduce balancing costs [10]. Haigh's data deposit of the British transmission register is the nearest published counterpart to the panel consumed here [11].

Two things are absent from all of it. No study measures the recording quality of the fields on which its own attrition statistic depends, and no study compares attrition across jurisdictions with the registers' definitional differences made explicit. The second absence is the more consequential, because the comparison is being made informally in policy argument all the same.

The stage-migration problem this paper runs into has a name in another literature. Feinstein, Sosin and Wells showed that changing the point at which a population is classified changes every survival statistic computed on it, without anything in the world changing [12]. Three registers that begin counting at three different points of the connection journey are three different classifications of the same underlying process, and the cross-register contrast inherits exactly that pathology. The estimator used here for exit under censoring is the Aalen-Johansen cumulative incidence [13], and every proportion carries a Wilson score interval [14].

The British leg of this paper is not re-derived. The transmission-entry capacity snapshot panel is consumed from a companion study in the same programme, which built it, documented its semantics and reported its own exit measure on it [15]. That study reports queue exit as a disappearance from the register, pools withdrawal, termination and administrative re-identification into that measure, and records that re-identification could not be checked on the 2023 snapshots. This paper adopts that definition unchanged and does not restate its findings. Where a British number is needed it is cited rather than recomputed, and the one place where the two studies touch the same question, whether disappearance is a reliable exit measure, they agree: the companion records the confound as unresolved and Section 5.6 here records the attack on it as inadmissible.

The position is therefore narrow and stated as such. This paper does not add an attrition estimate to the literature. It adds a measurement of whether the three registers currently support one.

## 3 Data and provenance

Three registers, all open downloads, no account and no access wall bypassed anywhere. File names, sizes, sha256 digests and retrieval URLs are recorded in the repository manifest; the total stored is about 17.8 MB.

The United States source is the Lawrence Berkeley National Laboratory complete interconnection-request file through 2025, 38,201 request rows with a codebook sheet [1]. The analysis cohort is the 22,279 generation requests entering between 2000 and 2020, representing 3,577.4 GW of requested capacity. That cohort is fixed before any attack and its size is printed by every script in the adversarial suite as a gate.

The Irish source is nine EirGrid and ESB publications covering the Enduring Connection Policy batch results and the two contracted-generator reports of 28 November 2025 [16]. Only one Irish cohort carries recoverable per-project transitions: the ECP-2.2 transmission Category A leg, 28 projects, restated in the October 2024 publication with an explicit status column. The batch application window closed at the end of September 2021 under the regulator's ECP-2 decision [4], so the October 2024 restatement is a queue age of about 3.1 years.

The British source is the transmission-entry capacity snapshot panel of the companion study [15], [17], seven snapshots from 14 February 2023 to 17 July 2026, 11,801 project-snapshot rows. It is consumed as delivered.

### 3.1 The institutional coding table

The released coding table records five queue designs on five dimensions with primary-source citations: the pre-reform British first-come-first-served register under the connection and use of system code [17]; British Gate 2 under the reform package approved on 15 April 2025 [3]; the United States serial baseline under Order No. 2003 [18]; United States first-ready clusters under Order No. 2023 and Order No. 2023-A [19]; and Ireland's annual capped ECP-2 batches [4]. The dimensions are admission rule, study design, entry readiness requirement, milestone regime and source. The table is documentary. No statistic in this paper is estimated from it, and it is released so that a later study with the identifying variation this one lacks can code designs consistently.

### 3.2 The definitional crosswalk

The released crosswalk records, for each register, the entry event, the entry stage, the loose exit event, the strict exit event, the connection event and the committed-stage proxy. Its rows say plainly what the three registers do not share. The United States entry event is the interconnection request, the earliest and cheapest point of entry, and its exit event is an explicit withdrawn status. Ireland's entry event is membership of a published batch list that is planning-permission filtered before entry, and its exit events are the explicit statuses Removed, for a hard removal, and Removed or Lapsed for the looser reading. Great Britain's entry event is first appearance in the snapshot panel, its entry stage is the transmission entry agreement, which is the most committed stage of the three, and its exit event is disappearance from a later snapshot without reaching Built, because the register carries no explicit exit status. Section 5.3 certifies that last row against the delivered files.

## 4 Method

### 4.1 The estimand, and why it is not a comparison

The quantity each register can report is a cohort exit share: the fraction of an entry cohort that leaves without connecting, by a stated queue age, on a stated basis. That quantity is well defined within a register. It is not well defined across registers, because the three cohorts are constituted at three different points of the connection journey and the three exit events are three different things. This paper reports the within-register quantities as an atlas and does not form a cross-register estimand.

The reason for that decision is measured rather than asserted, and it is given in Section 5.4. An earlier version of this work formed the cross-register ratio, matched it on horizon and on commitment stage, and reported the cut that most preserved the difference as a bound. Both of the attacks that produced that reading were unfailable by construction. Each conditioned the attacked population on not having experienced the counted event, so the attacked rate was bounded above by the naive rate with probability one and the ratio could only fall. No numeric threshold separating the verdict labels was ever fixed in advance. Those verdicts are withdrawn.

### 4.2 Estimation under censoring

United States exit is estimated as the Aalen-Johansen cumulative incidence of withdrawal with connection as the competing risk [13], read at a stated queue age, measured from either the interconnection-request date or the interconnection-agreement date. Every member of the 2000 to 2020 cohort is observed for at least five years, so at the horizons reported here there is no censoring before the read-off point and the estimator reduces to a count. Undated exits are treated as censored, which makes the all-regions figure a lower bound and is the reason the timed figures are quoted on the four-region date-complete footprint, with Section 5.2 as the test that this restriction is not itself a selection.

Irish and British exit are counts, with Wilson score intervals [14]. Capacity-basis figures are reported alongside count-basis figures throughout and are claimed nowhere: capacity is dominated in each register by a small number of very large requests whose mix differs across jurisdictions.

### 4.3 The adversarial protocol and the certified claim set

The claim set was cut from thirty-four candidate statements to five before any attack was designed, on four grounds: the claim rested on an attack that could not fail, the claim was not separable from one already kept, the claim's own intervals did not support it, or the confound behind it could not be tested on open data. The register that records this, its falsification conditions, its two mandatory positive controls per attack and a later amendment that added four more controls and tightened one condition, was written blind to the attack code and to the results files, and is appended to the repository unaltered.

Each attack was inadmissible until both of its controls had run unchanged and returned the required verdicts: a claim-false control, in which the claim is false by construction and the attack must overturn it, and a claim-true control, in which the claim is true by construction and the attack must sustain it. That second control is the one that matters, because an attack that fires on everything is not evidence. One of the five attacks failed it, and its computed result is withheld from this paper entirely rather than reported with a caveat.

Table 1 records the outcome.

Table 1. The five registered claims and their attack outcomes.

| claim | subject | outcome |
|---|---|---|
| C1 | the never-committed stratum is a real distinction rather than a recording failure | OVERTURNED |
| C2 | the date-complete footprint is not a selected subpopulation | SURVIVES |
| C3 | the cross-register ratio is non-identified in a two-sided sense | OVERTURNED |
| C4 | the released crosswalk is true of the registers as delivered | SURVIVES |
| C5 | the British exit rate is not an artefact of the entry snapshot | UNTESTED |

### 4.4 The derived specification space

Robustness in this literature, and in the earlier draft of this paper, is normally explored one dimension at a time from a chosen base specification, with the extremes of those single-dimension sweeps reported as if they bounded the whole space of defensible choices. They do not. A star through a base cell reaches the arms of the space and never its corners.

The space here is therefore derived from the pipeline's own source by static inspection rather than written down. Six dimensions are recovered: the horizon constant the panel builder reads every cumulative incidence off; the two footprint labels of its own footprint loop; the two start-date columns it passes to the estimator; the two denominator bases it passes to its share function; the technology levels its committed-cohort loop names, plus the pooled level its all-technology callers use; and the two Irish exit vocabularies the Irish builder defines as module-level literals. The product is 576 cells, all admissible, all evaluated. Twenty-one further varying constructs found by the audit are dismissed in the script with a written reason each, from the workbook sheet name to the Irish name matcher's stopword list.

Two disciplines are applied before the extremes are read. The base cell is reproduced through the envelope script's own statistic function and checked against the pipeline's stored output component by component, and a guard requires every dimension to move the statistic somewhere in the space, so that a dimension whose levels never reach the estimator cannot pad the cell count while bounding nothing.

## 5 Results

### 5.1 The interconnection-agreement date is missing on most of the rows we know should carry it

The commitment flag is the presence of an interconnection-agreement date. Its recording quality can be measured without any assumption, because commercial operation is a known-positive class: a project in operation has executed an agreement, so a missing date on such a row is a recording failure and nothing else.

Of the 4,191 rows of the 2000 to 2020 cohort in commercial operation, 56.91 per cent carry no agreement date. The failure is not uniform noise. By region it runs SPP 1.0000, Southeast 0.9604, PJM 0.8395, NYISO 0.8259, ISO-NE 0.5856, West 0.5055, CAISO 0.1638, ERCOT 0.1111 and MISO 0.0688. Two of the four regions carrying the paper's timed figures, PJM at 0.8395 and ISO-NE at 0.5856, are among the worst.

Under the flag as registered, 0.8234 of the cohort carries no agreement date, 0.7881 of that stratum is withdrawn and 0.3386 of its complement is withdrawn. Correcting the flag within each region at that region's own known-positive failure rate, with a fixed seed, moves the three quantities to 0.2959, 0.8404 and 0.6533. The share of the cohort that never reaches commitment is the quantity a stage-matched comparison depends on, and it moves by a factor of nearly three under a correction estimated from the register itself.

The attack's threshold was fixed in advance at a missing-date share above 0.20 and it is cleared by a wide margin. Its claim-false control, blanking the agreement date on 40 per cent of the rows that carry it, returned 0.7516 and the required overturn. Its claim-true control, repairing every operational row so the flag is perfect on the only class whose status is known, returned 0.0000 and the required sustain. A later amendment added a differential control, concentrating the blanking on 650 of the 2,602 non-withdrawn rows that carry the date, which returned 0.6762 and the required overturn. The same amendment recorded, before the run, that only one of the attack's three triggers could fire under the registered correction, so this is one test clearing its threshold and not three independent tests agreeing.

We withdraw the claim that the never-committed stratum is a real distinction, together with the mixture weight and the two stratum rates an earlier draft reported for it. What remains is the diagnostic itself, and it is a finding: the field on which every published stage-matched interconnection comparison would rest is not recorded well enough to carry one. Every rate in this paper measured forward from the agreement date is stated with that caveat attached at the point it appears.

One qualification is recorded rather than resolved. Whether the pre-commitment stratum is a property of commitment or of the agreement-date instrument cannot be separated in these data. The register carries four dates and one status and no second commitment instrument, and any duration-based proxy would condition on not having withdrawn, which is the defect described in Section 4.1. The recording half of that confound is what is tested above; the instrument-equivalence half is a stated limitation.

### 5.2 The date-complete footprint is not a selection on withdrawal propensity

Withdrawal dates are recorded on 0.988 of withdrawn rows in ISO-NE, 0.983 in PJM, 0.982 in CAISO and 0.938 in MISO, but on only 0.726 in SPP, 0.487 in ERCOT, 0.487 in NYISO, 0.350 in the Southeast and 0.121 in the non-ISO West. Timed figures are therefore quoted on the first four regions. That restriction would be fatal if those four regions also withdrew at a different rate from the rest of the country, because the restriction would then be a selection on the outcome.

Status, unlike date, is complete in every region, so the lifetime withdrawn share tests it. Inside the footprint that share is 0.7125 on 11,079 rows; outside it is 0.7049 on 11,200 rows. The difference is 0.0076 against a band fixed in advance at 0.0200. On the capacity basis the two shares are 0.7645 and 0.7409, a difference of 0.0236, which the register does not adjudicate on and which is reported here without a verdict word.

The controls behaved as required. A mask built from the data as the four regions with the highest lifetime withdrawn share, which is a selection on the outcome by construction, gave 0.0703. A random mask of the same size gave 0.0065. The amendment attached a pre-committed consequence to the first of those, so the threshold could not be moved after the number was seen.

The footprint restriction is therefore a data limitation and not a selection, and it is the one methodological choice in this paper that came through its attack intact.

### 5.3 The released crosswalk is true of the registers as delivered

The crosswalk's decisive row is the claim that Great Britain records no exit. If any British column encoded withdrawal, termination or relinquishment, the disappearance measure would have been unnecessary and the crosswalk would misdescribe the register it releases.

A fixed nine-term lexicon, case insensitive, was applied to the distinct values of every string column of each register: withdraw, terminat, cancel, laps, remov, expire, relinquish, surrender and revoke. Across the 11,801 project-snapshot rows of the consumed British panel and its 10 string columns, 0 rows match any term. The Irish restatement carries exactly five statuses, Contracted, Energised, Lapsed, Live and Removed. The United States register carries exactly the four documented status values, active, operational, suspended and withdrawn, after the unknown residual is dropped.

Three controls passed. Substituting the United States panel into the British slot puts a lexicon term on 0.6352 of rows, far above the threshold of 0.0050. Replacing every British string cell with one of three neutral tokens gives 0.0000. The amendment added a control at the threshold rather than at the middle of the range, adding one string column carrying the token Terminated on 118 of the 11,801 rows, which gives 0.0100 and confirms that the scanner reads every string column including one it has never seen.

The crosswalk is certified. This is the paper's most durable output, because it is a statement about delivered files rather than about behaviour.

### 5.4 The cross-register ratio is a property of the cut

Two independent exercises establish this, one registered in advance as an attack and one derived from the pipeline's source.

The registered grid enumerated the specification choices from the panel builder and the data rather than from a list: two bases, eleven footprints including each region separately, two stages, seventeen technologies, eight horizons and two Irish exit definitions, giving 5,216 cells after the retention rule and 1,760 stage-matched cells. Of those 1,760, 710 breach the claim that every stage-matched interval contains parity, and they breach it in both directions: 402 cells have an interval lower bound strictly above 1.00 and 308 have an upper bound strictly below 1.00. Stage-matched point ratios run from 0.0000 to 15.8868. The extreme cut, printed by the script rather than chosen, is footprint MISO, stage from signed agreement, technology Other, horizon 1.0 years, capacity basis and the strict Irish definition, with a United States denominator of 90, rates of 0.9805 against 0.0617, a ratio of 15.8868 and an interval of 4.0739 to 50.1656 that bounds that one cell and nothing else. Restricting to the project basis alone, so that the verdict cannot be an artefact of the capacity approximation, 323 of 880 stage-matched cells still breach.

The envelope check evaluates the ratio over the product space that the pipeline's own source carries, which is a narrower space than the registered grid and therefore a lower bound on the dispersion. The published cut reproduces exactly first: the envelope script's own statistic function returns a United States leg of 0.3563 and an Irish leg of 0.2143, identical to the stored pipeline output, for a quotient of 1.6626 against the pipeline's 1.6626 at a difference of zero. Over the 576 admissible cells the ratio then runs as follows. The minimum is 0.0000 at D_horizon=1.0, D_footprint=iso_complete, D_stage=ia_date, D_basis=cap, D_tech=Solar+Battery, D_ie_exit=LOOSE_EXIT. The maximum is 11.1750 at D_horizon=5.0, D_footprint=iso_complete, D_stage=q_date, D_basis=cap, D_tech=Wind, D_ie_exit=STRICT_EXIT.

A one-at-a-time star through the published cut touches 15 of those 576 cells, 2.60 per cent of the space, and spans 0.0401 to 4.9902. Both true extremes lie outside it, the minimum by 0.0401 and the maximum by 6.1848. The published reading of 1.6626, which the earlier draft offered as the cut that most preserved the difference, sits 9.5124 below the true maximum of the space it was drawn from.

We withdraw the claim that the cross-register ratio is non-identified, and we withdraw the cut that was published as its least favourable defensible reading. The correct statement is stronger and less comfortable: the ratio is identified in whichever direction the choice of exit definition, footprint, technology, stage, horizon and basis selects, which is the same as saying it is a property of the cut. A quantity whose admissible range spans two orders of magnitude cannot carry a claim about queue design in either direction, and this paper makes none.

### 5.5 The atlas

Table 2 sets out what each register reports on its own terms. No row carries a verdict word, no row is a bound, and no pair of rows is offered as a comparison.

Table 2. Cohort exit shares in three registers, each on its own definitions.

| register and cut | exit share | basis | n |
|---|---:|---|---:|
| United States, lifetime status, 2000 to 2020 cohort | 0.7087 | count | 22,279 |
| United States, lifetime status, 2000 to 2020 cohort | 0.7519 | capacity | 3,577.4 GW |
| United States, from request, h = 3.1 y, date-complete footprint | 0.5035 | count | 11,079 |
| United States, from request, h = 3.1 y, all regions | 0.3300 | count | 22,279 |
| United States, from request, h = 3.1 y, date-complete footprint | 0.5488 | capacity | 1,664.0 GW |
| United States, from signed agreement, h = 3.1 y, date-complete footprint | 0.3563 | count | 2,416 |
| United States, from signed agreement, h = 3.1 y, all regions | 0.2529 | count | 3,934 |
| Ireland, ECP-2.2 transmission leg, h = 3.1 y, loose exit | 0.2143 | count | 28 |
| Ireland, ECP-2.2 transmission leg, h = 3.1 y, strict exit | 0.0714 | count | 28 |
| Ireland, ECP-2.2 transmission leg, h = 3.1 y, loose exit | 0.2170 | capacity | 2,226.3 MW |
| Great Britain, first seen December 2023, h = 2.6 y, disappearance | 0.0864 | count | 486 |

The two United States rows measured from the signed agreement inherit the recording failure of Section 5.1 and are printed here only because withholding them would leave the atlas incomplete. The lifetime rows do not: status is complete in every region and those two figures reproduce the custodian's own published headline to within a rounding of the capacity shares [1].

The Irish rows rest on 28 projects, with 19 Contracted, 1 Energised, 2 Live, 2 Removed and 4 Lapsed. The loose exit share of 0.2143 carries a Wilson interval of 0.1021 to 0.3954 and the strict share of 0.0714 one of 0.0198 to 0.2265. Those two intervals overlap across almost their whole length, so the pair is two imprecise estimates of the same quantity and not a definitional finding, and an earlier draft's reading of the pair as a swing is withdrawn. Connection, that is the Energised status, is 0.0357 with an interval of 0.0063 to 0.1771.

Full Irish batch attrition cannot be pinned from the open publications at this gate. The initial Category A list is 85 projects, of which the word-position extractor parses 84, at 2,880.4 MW parsed against 2,897 MW stated. That list splits into the 28-project transmission leg used here and a larger distribution leg whose per-project statuses were not resolved. The contracted reports of 28 November 2025 give progression rather than attrition, because attrited projects are simply absent from them: 21 of the 84 initial-list projects appear on the contracted list of 128 generators, a progression lower bound of 0.25. This is a sourcing limit and not a withdrawn claim: the quantity exists and the open publications do not carry it.

The British row is a disappearance measure and carries the untested entry-snapshot confound recorded later in this section. Of the 486 projects first seen on 8 December 2023, 42 had left without reaching Built by the final snapshot and 12 had reached Built, a built share of 0.0247 with an interval of 0.0142 to 0.0427, leaving 432 queued. The existing-stock cohort at the first snapshot, 953 projects at mixed queue ages up to 3.42 years, shows an exit share of 0.0567 and a built share of 0.3757; it is context and not an entry cohort. Both figures come from the companion study's panel and definitions [15].

United States exit at h = 3.1 years measured from the signed agreement varies widely by technology, and every one of these figures inherits the recording failure measured above: Solar 0.1209 on 1,096 rows, Wind 0.4224 on 1,439, Gas 0.2480 on 392, Battery 0.0437 on 157 and Solar plus Battery 0.0246 on 237. The committed cohort's technology mix is Wind 0.370, Solar 0.341, Gas 0.105, Other 0.057, Battery 0.040, Hydro 0.031, Coal 0.029 and Diesel 0.008. These are description. An earlier draft used the technology dimension to argue that composition moves the cross-register contrast; that argument is withdrawn, because the technology that moves it was chosen after inspecting which technology the Irish batch is heavy in, and because Section 5.4 shows the contrast moves under every dimension.

### 5.6 What could not be tested

Whether the British exit rate depends on which snapshot is used as the entry gate remains untested, and the honest report is that the attack designed to test it failed its own claim-true control.

That control built a synthetic seven-snapshot panel of 1,000 projects in which exit is independent of the entry snapshot by construction, at a fixed probability of 0.086. The attack's statistic is the range of exit shares across the six entry cohorts, and the registered band for sustaining the claim capped that range at 0.03. The control returned 0.0356. The band sits inside the noise floor of its own statistic: the binomial standard error of a rate of 0.086 is 0.0249 at the control's smallest cohort of 127 projects, and the statistic is the range of six such estimates. The attack cannot separate a real dependence on entry snapshot from sampling variation, and repairing it requires a new falsification condition, which under the protocol is not a decision the analyst may take after seeing a number.

The licensing claim-false control did fire, returning a range of 0.2109 against a designed spread of 0.18, so the statistic is not inert. It is the claim-true side that fails, and that is the side that matters. The attack's computed result on the real panel is withheld from this paper and from its results files. The confound is reported as untested, and the British exit share of 0.0864 is printed above with that label rather than with a stability claim.

Three further questions are recorded as out of reach in these data rather than as findings. Whether queue design affects attrition at all cannot be answered without within-register design variation and a control group, and this was the project's motivating question. Whether a United States signed agreement, an Irish batch connection offer and a British transmission entry agreement are the same commitment stage cannot be established from open data, so the crosswalk labels the alignment as an alignment wherever it is used. And Irish full-batch attrition including the distribution leg is not resolvable from the open publications at this gate.

## 6 Discussion

### 6.1 What this means for the reform debate

Three reform programmes are being argued from attrition statistics, and the statistics are not commensurable. That is a narrower claim than saying the reforms are wrong, and a more useful one, because it identifies what would have to change.

The British figure is the most vulnerable to misreading. It looks like the lowest attrition of the three, and it is measured on the most committed population, with the loosest exit instrument, over the shortest window, by disappearance from a register that carries no exit status. Reading it as evidence that a reformed queue sheds fewer projects requires assuming away all four of those differences. The companion study reaches the same conclusion from the other direction, reporting that the British register accumulated rather than cleared over the same period [15].

The United States figure is the most cited and the most exposed to Section 5.1. Its lifetime form, which is what the custodian publishes, does not depend on the agreement date and is not affected [1]. Every stage-conditional refinement of it is. A reader who wants a commitment-stage comparison, which is the comparison the cross-jurisdiction question actually needs, has to build it on a field that is missing on 56.91 per cent of the rows whose status we know.

The Irish figure is honest and small. Twenty-eight projects with an interval from 0.1021 to 0.3954 will not settle anything, and the batch design's effect on attrition cannot be read off one batch leg.

### 6.2 Why design effects are estimable within a register and not across them

Within a register, a design change is a change in one institution holding the measurement instrument fixed. The British reform, the American cluster transition and the Irish batch cycle are all within-register changes of that kind, and each is in principle estimable against a pre-reform cohort in the same register on the same definitions. Across registers, the design difference and the measurement difference are the same variable, and no amount of matching separates them, because matching is itself a choice over the space Section 5.4 measures.

This is not a claim this paper tests, and it is offered as a proposition for design rather than as a result. It does, however, follow from what is tested: if a quantity moves from 0.0000 to 11.1750 across the specification choices a single pipeline's source code carries, the analyst's cut is doing more work than the institutions are.

### 6.3 What would identify a design effect, and what this paper releases towards it

Three things would be needed. A register that records exit explicitly, at a stated stage, with the date. A reform with a defined pre-period and post-period in the same register, so the design change is not confounded with the instrument. And a cohort large enough that the comparison is not dominated by one leg's interval.

None of the three registers currently supplies all three. The most tractable route is within-register: the British reform has a pre-period and a post-period in one register, and its principal missing ingredient is an exit status, which is a register-design decision and not a research problem. The recommendation to system operators is narrow and cheap: record exit explicitly, with a date and a reason, and record the agreement date on every row that has one. The second half of that is a repair to an existing field rather than a new one.

What this paper releases towards that is the crosswalk, certified in Section 5.3 against the delivered files, the institutional coding table, and the recording diagnostic of Section 5.1 as a precondition any future comparison should report before its estimate.

### 6.4 Limitations

The paper's principal limitation is the one it measures. Beyond it: the Irish arm is one batch leg of 28 projects and its distribution counterpart is unresolved; the British arm is a disappearance measure on a panel beginning in February 2023 with an untested entry-snapshot confound; the commitment-stage alignment across three jurisdictions is an alignment and not an equivalence, and no open data establishes legal equivalence; the capacity basis is reported everywhere and claimed nowhere; and the derived specification space is a lower bound on the true space, because it enumerates only the levels the code names and cannot see a parameter varied by editing a file between runs.

## 7 Conclusion

We set out to ask whether connection-queue design drives attrition across three jurisdictions and we report that the registers do not currently support the question. The United States register does not record the interconnection-agreement date on 56.91 per cent of the rows whose commitment status is certain, and correcting that failure within region moves the share of the cohort with no recorded agreement from 0.8234 to 0.2959. Great Britain's register records no exit event at all, on 0 of 11,801 project-snapshot rows across 10 string columns. Ireland's one cohort with per-project transitions has 28 projects. The cross-register ratio that a comparison would rest on runs from 0.0000 to 11.1750 over the 576 specifications the pipeline's own code carries, and the reading an earlier draft published as its least favourable defensible cut sits 9.5124 below the top of that range.

Two claims survive. The four-region footprint on which the timed United States figures are quoted is not a selection on withdrawal propensity, at a difference in lifetime withdrawn share of 0.0076. The definitional crosswalk released here is true of all three registers as delivered.

What we offer is an atlas, two artefacts and a precondition. The atlas states what each register measures and from where. The crosswalk and the coding table let the next study align three registers deliberately. The precondition is that a cross-jurisdiction attrition comparison should report the recording quality of the fields it conditions on before it reports its estimate. On the evidence here, that check is not currently passed by the register most often cited.

## References

[1] Rand, J., Cheyette, A., Talley, C., Zhang, S., Gorman, W., Wiser, R., Seel, J., Jeong, S., and Kahrl, F. (2026). Queued Up: 2026 Edition. Characteristics of Power Plants Seeking Transmission Interconnection As of the End of 2025. Lawrence Berkeley National Laboratory, Berkeley CA. DOI 10.2172/3376147.

[2] Rand, J., Manderlink, N., Zhang, S., Talley, C., Gorman, W., Wiser, R. H., Seel, J., Mulvaney Kemp, J., Jeong, S., and Kahrl, F. (2025). Queued Up: 2025 Edition. Characteristics of Power Plants Seeking Transmission Interconnection As of the End of 2024. Lawrence Berkeley National Laboratory, Berkeley CA. DOI 10.2172/3008763.

[3] Ofgem (2025). Decision on the connections reform package (TM04+), approved 15 April 2025; Gate 2 Criteria Methodology Final Decision, April 2025; CUSC modifications CMP434 and CMP435. Office of Gas and Electricity Markets, London. https://www.ofgem.gov.uk

[4] Commission for Regulation of Utilities (2020). Enduring Connection Policy Stage 2 (ECP-2) Decision, CRU/20/060, 10 June 2020. https://www.cru.ie

[5] Gorman, W., Mulvaney Kemp, J., Rand, J., Seel, J., Wiser, R., Manderlink, N., Kahrl, F., Porter, K., and Cotton, W. (2025). Grid connection barriers to renewable energy deployment in the United States. Joule, 9(2), 101791. DOI 10.1016/j.joule.2024.11.008.

[6] Johnston, S., Liu, Y., and Yang, C. (2023). An Empirical Analysis of the Interconnection Queue. NBER Working Paper 31946, National Bureau of Economic Research, Cambridge MA. DOI 10.3386/w31946.

[7] Boff, D. S., and Barrows, S. E. (2023). Waiting in Queue: A Historical Evaluation of Interconnection Policy. PNNL-34350, Pacific Northwest National Laboratory, Richland WA. DOI 10.2172/1996548.

[8] Pollitt, M. G., Duma, D., Mitchell, R., and Covatariu, A. (2026). Managing Great Britain's electricity distribution connection queue: lessons from auction theory and a potential position trading system. Utilities Policy, 98, 102099. DOI 10.1016/j.jup.2025.102099.

[9] De Santi, F., Meeus, L., Beckstedde, E., Delarue, E., and Vitiello, S. (2025). Managing connection queues in distribution networks with flexible connection agreements. Applied Energy, 396, 126260. DOI 10.1016/j.apenergy.2025.126260.

[10] McCallion, A. (2026). Can a network congestion-optimised grid connection queue reduce balancing costs? OIES Paper EL 64, Oxford Institute for Energy Studies, Oxford, hosted on EconStor. https://hdl.handle.net/10419/339529

[11] Haigh, P. (2026). UK TEC Register 2018-2024. Open Science Framework project deposit. https://osf.io/8cmur

[12] Feinstein, A. R., Sosin, D. M., and Wells, C. K. (1985). The Will Rogers phenomenon: stage migration and new diagnostic techniques as a source of misleading statistics for survival in cancer. New England Journal of Medicine, 312(25), 1604-1608. DOI 10.1056/NEJM198506203122504.

[13] Aalen, O. O., and Johansen, S. (1978). An empirical transition matrix for non-homogeneous Markov chains based on censored observations. Scandinavian Journal of Statistics, 5(3), 141-150.

[14] Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association, 22(158), 209-212. DOI 10.1080/01621459.1927.10502953.

[15] Zhane, K. (2026). The zombie queue: attrition in the Great Britain transmission-entry-capacity register and the developer balance-sheet margin. Companion working paper, this research programme.

[16] EirGrid and ESB Networks (2021-2025). Enduring Connection Policy batch results publications (Joint System Operator and Transmission System Operator) and TSO Contracted Generators reports of 28 November 2025. https://cms.eirgrid.ie

[17] National Energy System Operator (2024). Transmission Entry Capacity register and Connection and Use of System Code guidance. https://www.neso.energy

[18] Federal Energy Regulatory Commission (2003). Standardization of Generator Interconnection Agreements and Procedures, Order No. 2003. 68 FR 49846, 19 August 2003. https://www.ferc.gov

[19] Federal Energy Regulatory Commission (2023). Improvements to Generator Interconnection Procedures and Agreements, Order No. 2023, Docket RM22-14-000, issued 28 July 2023; Order No. 2023-A, issued 21 March 2024. 88 FR 61014; 89 FR 27006. https://www.ferc.gov

## Appendix

### Appendix A. The derived specification space in full

Six dimensions, 576 cells in the product, all admissible, all evaluated, coverage 1.000.

| dimension | levels | recovered from |
|---|---|---|
| D_horizon | 1.0, 2.0, 3.0, 3.1, 4.0, 5.0 | the horizon constant of the United States panel builder |
| D_footprint | all_regions, iso_complete | the labels of that builder's own footprint loop |
| D_stage | q_date, ia_date | the start-date columns passed to the estimator |
| D_basis | cap, count | the denominator bases passed to the share function |
| D_tech | pooled, Solar, Wind, Battery, Gas, Solar+Battery | the technology loop, plus the pooled level its all-technology callers use |
| D_ie_exit | LOOSE_EXIT, STRICT_EXIT | the two exit vocabularies of the Irish panel builder |

The enumerator refused the footprint loop directly, because the second element of each of its tuples is a runtime data frame rather than a literal, and the labels were recovered from the tuple literals instead. It also refused the space three times over varying constructs no dimension claimed, and each of those is now dismissed in the script with a written reason.

### Appendix B. British first-seen cohorts

Every first-seen cohort of the consumed panel, reported for completeness; only the December 2023 cohort is used above, and none carries a stability claim.

| first seen | n | exited without Built | reached Built | still queued | exit share |
|---|---:|---:|---:|---:|---:|
| 14 February 2023 (existing stock) | 953 | 54 | 358 | 541 | 0.0567 |
| 8 December 2023 | 486 | 42 | 12 | 432 | 0.0864 |
| 1 June 2024 | 282 | 20 | 0 | 262 | 0.0709 |
| 2 October 2024 | 88 | 4 | 6 | 78 | 0.0455 |

### Appendix C. Reproduction

All figures are produced by a deterministic seeded pipeline on open data. The panel builders, the adversarial attack suite, the envelope check and the machine-readable outputs are held in the project repository, together with the attack register, the run log, the withdrawn-string list and the envelope report. The rewritten atlas script reproduces the recording diagnostic and the registered-flag stratum shares independently of the attack that first computed them, from the persisted panel rather than from the attack's output.
