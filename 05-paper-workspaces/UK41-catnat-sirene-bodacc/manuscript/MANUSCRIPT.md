# Three Registers and One Certification Regime: What a French CatNat, SIRENE and BODACC Linkage Can and Cannot Measure
Target journal: Data and Policy (Cambridge University Press)
Manuscript type: Full-length research article
Status: Draft, written to its adjudicated outcome under an adversarial protocol in which every claim carries a falsification condition and every attack must pass a two-sided control before it is run on real data. Two claims survive, one is overturned and one has no admissible test. Every figure is produced by a deterministic seeded pipeline on three open French public registers.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

France certifies natural catastrophes by legal act: since 1982 every commune-level recognition (arrete de catastrophe naturelle) triggers a mandatory and universal compensation regime. We release the first open three-register build of that system, joining 247,701 GASPAR certification acts to the SIRENE establishment census and to the BODACC insolvency record: 22,294,044 establishments alive over 2021 to 2025 and 242,120 deduplicated opening judgments, frozen as panel uk41-panel-1.0.0 from 1.31 GB of open data requiring no account anywhere. The paper reports what that linkage can measure and what it cannot. Three results survive an adversarial protocol under which each attack had to pass a two-sided control before being run. The first is register geometry: the legal-seat commune differs from the physical establishment commune for 10.469 to 11.336 per cent of exposed rows, and lies inside the control set for 2.730 to 4.077 per cent of them, quoted as bands over a printed twelve-cell grid rather than as points. The second is a negative result about the seat address: permuting destination communes at random across the same 45,530 misassigned rows reproduces 89.5 per cent of the seat-versus-establishment discrepancy, and the discrepancy itself covers zero in three cohorts of three, so the seat address carries almost nothing beyond the mechanical fact that a tenth of rows change arm. The third is a bound far weaker than a six-cell robustness grid suggests: evaluated over a 768-cell specification space derived from the pipeline's own source, the matched establishment-closure margin runs from -24.9817 to +25.3755 per 1,000, against -2.4547 to +2.1838 on the six cells the paper's own attack examined. The specification, not the disaster, sets the answer.

## 1 Introduction

France runs the oldest and most complete state disaster-certification register in the world. Since the law of 13 July 1982 established the regime for the indemnification of victims of natural catastrophes [1], every commune-level recognition of a natural catastrophe (an arrete de catastrophe naturelle, hereafter a CatNat act) is a dated legal act, archived in the open GASPAR base and administered through Georisques [2]. Certification is not a statistic. It is the legal trigger for compensation under the mandatory CatNat regime codified in the Code des assurances [3], under which every property and business-interruption policy in the country carries catastrophe cover by law and a state-reinsured fund, the Caisse Centrale de Reassurance, stands behind the private insurers [4]. The regime is under active fiscal strain: clay-shrinkage subsidence after drought is now roughly a third of property indemnification and rising, and the sustainability of the scheme is a live question for the French public finances [5].

That institutional fact has an obvious empirical attraction. If certification is a dated, national, forty-four-year legal record of where compensated catastrophes happened, and if a firm register and an insolvency record can be joined to it, then the effect of compensated disaster on firm survival looks measurable at census scale. Supervisory models that propagate flood exposure into probability of default and loss given default rest on exactly that presumption [6], and the most directly comparable French evidence reports that firm survival falls by about 2 per cent and sales by about 8 per cent for up to five years after a flood, driven by intense week-long events [7].

This paper is about the second half of that sentence, not the first. We built the linkage, and we report what it will support. France publishes what most jurisdictions cannot: a firm register, SIRENE, that retains closed establishments with their cessation state rather than deleting them [8], and an open insolvency event record, BODACC, that publishes every collective-procedure judgment as a dated notice keyed to the debtor's registration number [9]. Load-bearing for what follows, SIRENE records two distinct addresses for every firm inside one register: the legal seat of the parent legal unit, and the physical address of each establishment. That makes it possible to compute the same quantity twice on the same firms under two address conventions, which is a test the United Kingdom's company register cannot run at all.

The paper was written to an adversarial protocol rather than to a hypothesis. Each claim was stated with a falsification condition; each attack was run first on a synthetic world built so the claim is false, where it must overturn, and then on a synthetic world built so the claim is true, where it must survive; only attacks that passed both controls were run on real data, and an attack that failed either control was deleted along with the claim it was supposed to test. Two rounds of that protocol reduced an initial set of seventy-eight statements to four, and then to two.

We report the following.

First, the artefact. We release the first open three-register build of French disaster certification: 247,701 CatNat acts at commune by peril by episode grain, the 43,700,154-row SIRENE establishment census reduced to a 22,294,044-row alive-window universe carrying both address concepts, and 769,512 BODACC collective-procedure notices reduced to 242,120 deduplicated opening judgments, frozen as panel uk41-panel-1.0.0. The build uses 1.31 GB of open data and requires no account at any source.

Second, the geometry of the join, which is the part of the address problem that is measurable without an estimand. Among exposed establishments, the seat commune differs from the establishment commune for 10.469 to 11.336 per cent of rows and lies inside the control set for 2.730 to 4.077 per cent, quoted as bands over an enumerated grid of no-seat and stale-code handling rules across three cohorts. Nearly a fifth of exposed rows, 19.512 per cent, belong to firms with establishments in more than one commune, and those firms carry 32.342 per cent of the events.

Third, a negative result. Once the geometry is known, the natural next question is whether the seat address carries information beyond the reassignment it mechanically performs. It does not. Permuting destination communes at random across the same 45,530 misassigned rows reproduces 89.5 per cent of the observed seat-versus-establishment discrepancy, and the discrepancy's paired interval covers zero in three cohorts of three. This is the opposite of the result an earlier draft of this work carried, and it was produced by an attack that passed both of its controls.

Fourth, the envelope. The one substantive margin that survived to the end, the matched establishment-closure margin, was adjudicated on a six-cell grid of outcome definition by control set. We then derived the specification space from the pipeline's own source by static inspection, obtained seven dimensions and 768 admissible cells, and evaluated the margin on all of them. The six cells span -2.4547 to +2.1838 per 1,000. The 768 cells span -24.9817 to +25.3755. A one-at-a-time star through the base cell reaches 13 of the 768 and would have published a range twenty-four points too narrow at the top.

Fifth, a measurement note that the envelope made visible. Every window in this design is dated from a single SIRENE stock vintage, so each period label is also a label on that vintage's recording state, and SIRENE dates between 7.98 and 33.57 per cent of a year's establishment closures onto 31 December. A window boundary here is an out-of-time displacement as well as a date.

We are explicit about altitude from the outset. No causal claim about disasters is made anywhere in this paper. Certification requires a commune request and a severity finding, so exposure is selected on damage, and the refusal record that would break the selection is not published: the open GASPAR files carry grants only. That is a fact about the register, and Section 6.5 separates it carefully from the claims this paper withdrew.

## 2 Related work and position

### 2.1 Where the substantive arm already is

We state this without softening. The substantive question, whether French firms fail more after floods, is occupied. Berardi and co-authors combine French firms' financial information and exact location with commune-level administrative flood data over 2004 to 2024 and report that for firms in municipalities hit by a flood, survival chances drop by about 2 per cent and sales by about 8 per cent, for up to five years, with the effects driven by intense floods lasting at least one week, larger inside the one-in-one-hundred-year floodplain, and present but attenuating for floods in neighbouring municipalities [7]. That study occupies the substantive arm on the same country and the same peril, with a finer intensity resolution than a binary certification indicator can reach.

Their intensity finding also explains why a design of the present shape should not expect to recover their result. If the response lives in intense, week-long events, then pooling every certification act into a binary commune-level treatment estimates a diluted average. And if certified communes spill over into their neighbours, then a control set defined as communes with no CatNat act contains partly treated units. Both biases run toward zero and they do not cancel. We treat this as a reason to report the linkage rather than the substantive estimate, not as a defence of a null.

### 2.2 The address problem is partly occupied, including in France

The nearest neighbour on the measurement side is the Banque de France study of flood hazard on firms' physical assets and its propagation to credit risk [6]. Its abstract states that aggregate economic losses at the establishment level appear much higher than at the headquarter level, and that current French insurance schemes reduce flood vulnerability for firms. So the establishment-versus-headquarter contrast has already been made in France, on flood, in the credit-risk channel.

Beyond France, the finding that the address you use changes the answer is published. Asset-level assessment of physical climate risk understates investor losses by up to 70 per cent, and portfolio value at risk by a factor of three to five and a half, when headquarters proxies replace geolocated productive assets [10]. Establishment-level temperature exposures behave differently from firm-level aggregates, and the aggregation to headquarters is offered as the explanation for weak firm-level results in earlier work [11]. This programme's own prior work reached a similar conclusion by inference across two registers, because the United Kingdom's company register carries only the registered office and the physical-site test could not be run inside it [12]. A related strand treats headquarters-versus-subsidiary geography as an object in its own right and finds that geographic dispersion raises rather than diversifies climate exposure [13].

Our contribution to that literature is negative and it is the more useful for being so. The published results measure the address problem on exposure or on modelled loss: counts of assets, aggregate damage, portfolio value at risk. We measure it on an estimand, twice on the same firms in one register, and then ask the question those studies cannot ask, namely how much of the movement is information and how much is arithmetic. On this estimand the answer is that almost all of it is arithmetic.

### 2.3 Establishment-level disaster survival is an old genre

Nor is establishment-level disaster survival analysis new. Geocoded plant-level survival, performance and entry around the 1995 Kobe earthquake, using building-level damage surveys, established within-area exposure resolution as the standard for the genre [14]. Establishment-level administrative-census survival after Hurricane Katrina, on the Longitudinal Business Database and the Economic Census, with the financing channel as the mechanism, is the canonical large-register precedent [15]. The mechanism a compensated regime is naturally read as supporting, that insurance holds firms in place, has itself been tested and found weak: business-interruption insurance after the 2011 Christchurch earthquake produced only weak and largely statistically insignificant evidence of a survival benefit [16]. We also note, and demote, the Hurricane Sandy market-liquidity study [17], which is correctly cited in the physical-risk literature but is not a disasters-and-firm-failure paper.

### 2.4 What is left, stated narrowly enough to hold

Three things survive the neighbours above, and none of them is a substantive result about disasters.

The build. No verified neighbour has released an open three-register join of a national certification register to a firm census and an insolvency event record, covering the establishment census including micro-firms and non-filing entities that balance-sheet samples exclude, with a court event rather than panel attrition as the outcome.

The negative result on the seat join. To our knowledge no published work computes the identical estimand twice on the same firms under two address conventions inside one register and then tests, by permutation, whether the difference between them is anything more than the reassignment itself. The test exists here because the register carries both addresses, and its answer is that the seat concept adds almost nothing.

The envelope. A robustness grid of six cells was the most any arm of this paper reached under its own protocol. Deriving the specification space from the source rather than writing it by hand widens it to 768 cells and widens the reported range by a factor of about eleven. That is a statement about how robustness is reported in this literature, and it is transferable.

## 3 Data

### 3.1 Three open registers, no account

The build uses three open French public registers, none of which requires registration, an account, or the circumvention of any wall. Provenance, byte counts, vintages and licences are in Table 1 and in the project data manifest, which also carries the sha256 digest of every downloaded file. Total network usage was 1,313,708,569 bytes (1.31 GB) against a self-imposed 2 GB cap, achieved by reading the large SIRENE parquet files through HTTP range requests over selected columns rather than downloading them whole.

Table 1. Data provenance. All sources open, no registration. Retrieval 2026-07-23 (GASPAR, SIRENE, BODACC 2024) and 2026-07-24 (BODACC 2021 to 2023 and 2025, SIRENE supplementary columns).

| register | source and publisher | vintage | licence | coverage used | access and bytes |
|---|---|---|---|---|---|
| GASPAR CatNat acts | files.georisques.fr, Ministere de la Transition ecologique [2] | 2026-07-08 | Licence Ouverte (Etalab) | 247,701 certification acts, 34,699 communes, event starts 1982-08-15 to 2026-05-09 | gaspar.zip, 9,621,641 bytes, full download |
| SIRENE StockEtablissement | static.data.gouv.fr, INSEE [8] | 2026-07-01 | Etalab open licence | 43,700,154 establishment rows; both address concepts | parquet range reads, 385,811,015 plus 279,488,238 bytes fetched of 2,193,088,813 remote |
| SIRENE StockUniteLegale | static.data.gouv.fr, INSEE [8] | 2026-07-01 | Etalab open licence | 29,803,585 legal units with administrative state | parquet range reads, 192,375,842 bytes fetched of 700,520,520 remote |
| BODACC procedures collectives | bodacc-datadila.opendatasoft.com, DILA [9] | parutions 2021 to 2025 | Licence Ouverte 2.0 | 769,512 collective-procedure notices, 242,120 deduplicated opening events | five CSV exports, 446,411,833 bytes, full download |

### 3.2 French field names and their translation

The registers publish French field and category names, which are kept verbatim in the pipeline and in this paper to preserve traceability to the source. Table 2 maps the load-bearing fields to English. Two field names carry the paper's central distinction: codeCommuneEtablissement is the INSEE commune code of an establishment's own physical address, whereas the siege (legal seat) is the establishment flagged etablissementSiege true, whose commune is the parent legal unit's registered-office commune.

Table 2. Field translation mapping (subset used).

| register | French field or label | English meaning |
|---|---|---|
| GASPAR | code_commune | INSEE commune code (5 characters, includes Corsican 2A and 2B) |
| GASPAR | lib_risque_jo | peril label |
| GASPAR | date_debut, date_fin | event start date, event end date |
| GASPAR | date_signature_arrete | date the certification decree (arrete) was signed |
| GASPAR | date_publication_jo | date of publication in the Journal Officiel |
| SIRENE etab | siren, siret | 9-digit legal unit identifier; 14-digit establishment identifier |
| SIRENE etab | etablissementSiege | true if this establishment is the current legal seat (siege) |
| SIRENE etab | etatAdministratifEtablissement | administrative state: A active, F closed |
| SIRENE etab | codeCommuneEtablissement | INSEE commune code of the establishment's physical address |
| SIRENE etab | dateCreationEtablissement | establishment creation date |
| SIRENE etab | dateDebut | start of the current administrative period (the closure period for closed rows) |
| SIRENE etab | activitePrincipaleEtablissement | main activity code (NAF) |
| SIRENE UL | etatAdministratifUniteLegale | administrative state: A active, C ceased |
| BODACC | familleavis = collective | collective-procedure (insolvency) family |
| BODACC | registre | RCS registration string containing the debtor SIREN |
| BODACC | jugement (nature, date) | judgment nature and judgment date |

Peril labels are kept in French in the pipeline and translated here: Inondations et/ou Coulees de Boue (floods and mudflows), Secheresse (drought, clay-shrinkage subsidence), Mouvement de Terrain (ground movement), Tempete (storm), plus smaller classes. Judgment natures translate as jugement d'ouverture de liquidation judiciaire (opening of judicial liquidation), redressement judiciaire (receivership), sauvegarde (safeguard) and cloture pour insuffisance d'actif (closure for insufficiency of assets, which is terminal rather than an opening and is excluded from the outcome).

### 3.3 The certification register and its perils

The GASPAR export parses to 247,701 certification acts at commune by peril by episode grain, covering 34,699 communes with at least one act over the full forty-four-year register. Two perils dominate: floods and mudflows (139,788 acts) and drought subsidence (43,570 acts), with ground movement (31,742) and storm (16,025) behind them. Drought is the fastest-growing compensated peril and the one the fiscal debate turns on [5]. Over 2021 to 2025 the register certifies 12,271 communes.

Near-universal ever-certification is the defining constraint of this register and it is measured, not assumed. After forty-four years, 88.08 per cent of French establishments sit in a commune that has ever had a CatNat act of some peril. This forbids any treated-versus-never-treated framing, because the set of communes with no act of any peril across the whole register is a residual of 501 communes holding 2.53 million establishments, dominated by dense metropolitan cores: the twelve largest are Paris arrondissements, and 56 per cent of those establishments sit in that top twelve. Identification, where any is attempted, therefore runs on event timing, peril and calendar cohort.

### 3.4 The insolvency record and its depth

BODACC collective-procedure notices for parutions 2021 to 2025 total 769,512, of which 765,983 are substantive announcements and the remainder rectifications (2,977) and cancellations (552). Of the initial notices, 93.13 per cent carry a parsable 9-digit SIREN in the registre field; the remainder are disproportionately natural persons trading without a printed registration, so any insolvency estimand built here is registered-entity insolvency. Notices deduplicate to 242,120 opening events dated by the judgment date: 165,515 liquidation openings, 68,280 receivership openings, 6,249 safeguard openings and 2,076 other openings. Portal depth begins in 2008, not 1982, so the insolvency margin is a 2021 to 2025 object. The join itself is near-perfect: at the gate, 99.98 per cent of unique 2024 debtor SIRENs matched to a SIRENE legal unit.

### 3.5 The frozen panel

The analysis runs on a single frozen panel, uk41-panel-1.0.0, built from the SIRENE stock of 2026-07-01, the GASPAR vintage of 2026-07-08 and the BODACC window of 2021 to 2025. The universe is the 22,294,044 establishment rows alive at the start of the observation window, drawn from the 43,700,154-row census by excluding rows with no commune code (367,493), missing creation date (3,417,249), a closure date missing or after the vintage (526 in total), and rows closed before 2021 or created after 2025 (17,620,842). Each surviving row carries both address concepts, its NAF activity section, an age band and a commune-size band. The universe spans 35,180 communes, and the primary control set is the 22,910 of them with no CatNat act of any peril over 2021 to 2025.

Cohorts are calendar-anchored. The flood-2023 cohort is the 1,480 communes with a flood act starting in 2023, of which 845 are clean, meaning no other CatNat act in the two years before certification. The flood-2022 cohort has 749 communes (509 clean) and the drought-2022 cohort 6,903 communes (4,813 clean), defined identically.

Refused-certification observability was re-pinned against the frozen GASPAR vintage. The eight member files carry certification grants only; none has a decision, refusal or non-recognition field, and a catalogue search surfaced no refusals dataset.

## 4 Method

### 4.1 The estimand and its cell match

One estimand is used throughout, with the outcome variable swapped between arms. For an establishment alive at the start of a calendar window, the outcome is an indicator of an event inside that window. The exposed group is establishments whose exposure commune lies in a certified cohort; the control group is establishments whose exposure commune lies in a control set. The exposure commune is either the physical establishment commune or the legal-seat commune of the parent legal unit, and switching between the two is the join question.

Let $E$ index exposed establishments and $C$ index control establishments, and let $y_j \in \{0,1\}$ be the outcome. The exposed rate is

$$ \hat p_1 = \frac{1}{|E|} \sum_{j \in E} y_j .$$

The control rate is direct-standardised to the exposed distribution over cells $c$ defined by the cross of NAF activity section, age band and commune-size band:

$$ \hat p_0 = \sum_{c \in \mathcal{C}} w_c^{E}\, \bar y_c^{C}, \qquad w_c^{E} = \frac{|E_c|}{|E|}, \qquad \bar y_c^{C} = \frac{1}{|C_c|}\sum_{j \in C_c} y_j ,$$

and the reported statistic is the excess

$$ \Delta = \hat p_1 - \hat p_0 ,$$

expressed per 1,000 establishments. Only cells populated in both arms enter. Matching proceeds up a fixed four-rung ladder: S0 raw with no matching, S1 commune size alone, S2 sector and size, S3 sector, age and size.

### 4.2 The adversarial protocol and its verdict mapping

The claims tested in the final round were four, each with a numeric falsification condition fixed before any real-data run. K1 stated that the seat commune differs from the establishment commune for at least 8 per cent of exposed rows and lies inside the control set for at least 3 per cent, under every combination of no-seat and stale-code handling and in all three cohorts. K2 stated an insolvency null with an upper bound. K3 stated the administrative-closure margin as a bound rather than a signed effect, with a reference of +7.35 per 1,000, which is 5 per cent of the exposed base closure rate. K4 stated that the seat-join discrepancy is dominated by mechanical arm reassignment rather than by information in the seat address.

Each attack was run twice on synthetic data before it was run once on real data. On a world constructed so the claim is false it must return OVERTURNED; on a world constructed so the claim is true it must return SURVIVES. An attack failing either control is deleted along with its claim, and no control was re-drawn after its verdict was seen.

### 4.3 The specification envelope

Robustness in this literature is customarily explored one dimension at a time from a chosen base cell, and the extremes of those single-dimension sweeps are reported as if they bounded the space of specifications. They do not. A star through a base cell touches $1 + \sum_d (|D_d| - 1)$ cells out of $\prod_d |D_d|$, which for the space derived here is 13 out of 768.

We therefore derived the space from the pipeline's own source rather than writing it down. A static-inspection tool parses the estimation scripts, discovers the constructs they vary (module-level literals, dictionary keys, loop iterables, keyword-argument literals), forms the product, and refuses to proceed while any varying construct is neither claimed as a dimension nor dismissed with a written reason. Cells may be marked inadmissible only where the combination cannot exist, never where it is unfavourable, and every exclusion records a reason from a closed vocabulary. Before enumeration the base cell is recomputed through the envelope's own statistic and checked against the frozen attack output; the run aborts on a mismatch.

### 4.4 Inference

Intervals come from a seeded commune-cluster bootstrap of 400 draws, which resamples whole communes so that within-commune correlation of outcomes is respected, and from a SIREN-cluster bootstrap of the same size, which resamples whole firms. The pipeline is deterministic with SEED = 0 and the only stochastic elements are those resampling schemes. The envelope reproduces the frozen base cell to an absolute difference of 0.000e+00 on the point estimate and on both interval endpoints, which is what ties the envelope's machinery to the pipeline's.

## 5 Results

### 5.1 The linkage and its geometry

The join exists and is near-complete. What it looks like is a first result in its own right, because the seat-versus-establishment divergence is the mechanism every address-artefact argument in this literature rests on, and here it is enumerated rather than asserted.

Two shares matter: m, the share of exposed establishment rows whose legal-seat commune differs from their own commune, and x, the share whose seat lies inside the control set, which is the part that moves a row across the treatment boundary. Both were evaluated over a programmatic 2 x 2 x 3 factorial of no-seat handling, stale-code handling and cohort, and all twelve cells were printed.

Table 3. Register geometry. Bands over the twelve printed cells of the no-seat by stale-code by cohort factorial, exposed establishments alive at the window start.

| quantity | band, per cent | minimum at | maximum at |
|---|---|---|---|
| m, seat commune differs from establishment commune | 10.469 to 11.336 | flood-2022, no-seat handling B, code handling D | flood-2023, no-seat handling A, code handling C |
| x, seat commune lies inside the control set | 2.730 to 4.077 | flood-2022, no-seat handling A, code handling D | flood-2023, no-seat handling B, code handling C |

The claim tested here, K1, required m at or above 8 per cent and x at or above 3 per cent in every cell. The m half holds comfortably: the lowest cell is 10.469 per cent. The x half does not, because the flood-2022 cohort puts 2.730 per cent of seats inside the control set, below the 3 per cent floor. The claim as registered is therefore overturned, and Table 3 is reported as an enumerated descriptor of the register with no floor under it.

Two further descriptors travel with it. The share of exposed rows whose parent firm has establishments in more than one commune is 19.512 per cent, and those firms contribute 32.342 per cent of the events: 344,182 distinct parent firms across 367,048 exposed rows, a mean of 1.0664 rows per firm and a maximum of 276. Rows with no seat row at all are 0.183 per cent of the flood-2023 cohort, 0.066 per cent of flood-2022 and 0.228 per cent of drought-2022; an earlier version of this work reported that share as zero and the correction is recorded here.

### 5.2 The seat join carries almost no information beyond arm reassignment

Knowing that a tenth of rows are placed differently under the two conventions does not tell us whether the seat address is informative. Two estimates computed on two overlapping but different subpopulations differ with probability one, and the expected size of that difference is set by the reassignment share, not by anything the seat concept knows. K4 tests the distinction directly: permute destination communes at random across the same misassigned rows, and see how much of the observed discrepancy survives.

On the real data, 45,530 exposed rows carry a seat commune different from their establishment commune. The observed discrepancy between the two joins is +0.32056 per 1,000. Permuting destinations across those same rows, 400 seeded draws, gives a null mean of +0.28678 with a 2.5 to 97.5 range of +0.24936 to +0.32390. The ratio of null mean to observed is 0.8946 against a registered survival floor of 0.70. In words, 89.5 per cent of the discrepancy is reproduced by reassigning the same rows at random.

Table 4. The seat-versus-establishment discrepancy by cohort, with paired commune-cluster intervals over 400 draws.

| cohort | discrepancy per 1,000 | 95 per cent paired interval | covers zero |
|---|---:|---|---|
| flood-2023 | +0.32056 | -0.0250 to +0.6428 | yes |
| flood-2022 | +0.34221 | -0.0922 to +0.8359 | yes |
| drought-2022 | -0.32157 | -1.7636 to +0.4988 | yes |

Zero is covered in three cohorts of three, against a registered floor of two. The attack's controls behave as they must: on a world built so the claim is false, where destination genuinely drives the discrepancy, the ratio falls to 0.2112 and every paired interval excludes zero; on a world built so the claim is true, the ratio is 0.8636 and all three intervals cover zero.

The reading is plain and it is negative. Choosing the seat join over the establishment join does move an estimate. But the movement is what reassigning a tenth of the sample at random would produce anyway, and on this estimand the seat address is not carrying information about exposure. That is a useful result for anyone working on a register that offers only the seat address, because it says the correction to hope for is not a signed adjustment but a bound on how much arbitrary reassignment the join performs, and Table 3 is the quantity to bound it with.

### 5.3 The closure margin on the registered grid

The one substantive margin that survived to the end is the administrative-closure margin: SIRENE administrative closure of any kind in the post window, which is far commoner than insolvency, together with a restricted definition requiring the parent legal unit also to be ceased. K3 states it as a bound and not as a signed effect. The attack evaluated a 2 x 3 grid of outcome definition by control set, with two resampling schemes, against a reference of +7.35 per 1,000.

Table 5. The closure margin on the registered six-cell grid. Excess per 1,000, exposed relative to the control rate direct-standardised to the exposed sector by age by commune-size distribution, flood-2023 clean cohort, establishment join, two-year post window.

| control set | outcome | excess per 1,000 | commune-cluster 95 per cent | firm-cluster 95 per cent |
|---|---|---:|---|---|
| primary (22,910 communes) | any closure | -2.4547 | -7.172 to +1.872 | -3.652 to -1.333 |
| primary (22,910 communes) | parent also ceased | +0.1314 | -3.867 to +4.341 | -0.854 to +1.164 |
| purge of 2016 to 2020 acts (16,140) | any closure | -0.6263 | -6.041 to +3.397 | -1.903 to +0.513 |
| purge of 2016 to 2020 acts (16,140) | parent also ceased | +2.1838 | -2.657 to +6.279 | +1.015 to +3.246 |
| department purge (3,702) | any closure | -0.4548 | -6.173 to +4.754 | -1.777 to +0.778 |
| department purge (3,702) | parent also ceased | +1.8778 | -3.124 to +6.688 | +0.733 to +2.995 |

Every computable point estimate is at or below the +7.35 reference, so the registered verdict is that the claim survives on this grid. The maximum upper endpoint over the twelve intervals is +6.6877 per 1,000, at the department-purge restricted cell under the commune-cluster scheme. No direction is attached to any point estimate: the two outcome definitions straddle zero, which is why the claim can only ever be a bound. The firm-cluster intervals are narrower than the commune-cluster ones on this margin, the opposite of what firm-level clustering usually implies, so closure risk here is more strongly clustered by commune than by firm.

### 5.4 The closure margin over the derived specification space

Six cells are not a specification space. The grid in Table 5 crosses two dimensions and holds five others still, and all five are things this pipeline varies elsewhere: the cohort, the clean-versus-all commune rule, the join concept, the horizon and the matching rung. Deriving the space from the source gives seven dimensions and 1,440 product cells, of which 672 are inadmissible under two written rules and 768 are admissible. All 768 were evaluated, coverage 1.000, no cell skipped.

The two exclusion rules are recorded rather than assumed. The pre-period windows are excluded as out of universe, because they end before the post window opens and a cell on them measures the pre-period placebo rather than the post-window margin. The department purge for the drought-2022 cohort is excluded as degenerate, because it leaves 483 control communes against the attack's own declared floor of 2,000.

Table 6. The envelope. Matched establishment-closure excess per 1,000 over the derived specification space, with the 400-draw commune-cluster interval at each winning cell.

| quantity | value per 1,000 | 95 per cent interval | winning cell | cells |
|---|---:|---|---|---:|
| minimum over the full derived space | -24.9817 | -44.0932 to -7.0673 | D_window=post_ext, D_join=commune, D_cohort=flood2023, D_clean=True, D_control=purgedept, D_outcome=any, D_rung=S0_raw | 768 |
| maximum over the full derived space | 25.3755 | +13.0589 to +34.4397 | D_window=post_ext, D_join=commune, D_cohort=flood2022, D_clean=False, D_control=purge1620, D_outcome=any, D_rung=S0_raw | 768 |
| minimum inside the fully matched sub-space of 192 cells | -6.5948 | -11.3452 to -1.9293 | D_window=post, D_join=commune, D_cohort=flood2022, D_clean=True, D_control=primary, D_outcome=any, D_rung=S3_full | 192 |
| maximum inside the fully matched sub-space of 192 cells | 8.5570 | +4.6775 to +12.1088 | D_window=post_ext, D_join=siege_commune, D_cohort=drought2022, D_clean=False, D_control=purge1620, D_outcome=any, D_rung=S3_full | 192 |

Three comparisons follow. A one-at-a-time star through the base cell touches 13 of the 768 evaluated cells, 1.69 per cent of the space, and spans -10.1982 to +0.8316. The true minimum sits outside that star, lower by 14.7835, and the true maximum sits outside it, higher by 24.5439. Against the registered six-cell grid of Table 5, which spans -2.4547 to +2.1838, the true minimum is 22.5270 lower and the true maximum 23.1917 higher. And of the 768 cells, 68 exceed the +7.35 reference while 34 fall below -7.35.

Two readings of the extremes, each stated with its cell rather than as an adjective. Both full-space extremes sit at the unmatched rung S0_raw, where nothing conditions on sector, age or commune size, and both sit at the three-year window. Inside the fully matched sub-space of 192 cells the range is about four times tighter, from -6.5948 to +8.5570, which is a defence of the cell match rather than of the bound. Even there, the maximum sits at the seat join and lies above the +7.35 reference, so full matching does not by itself pull the margin under the attack's own threshold.

### 5.5 Vintage displacement and the 31 December convention

Every window level of this space is dated from one SIRENE stock, the vintage of 2026-07-01, so a period label here is also a label on that vintage's recording state. Two measurements make the confound concrete.

Table 7. Recorded establishment closures in the frozen panel, by year of closure date, with the 31 December bulk-dating convention.

| year | closures recorded | closures dated 31 December | share on 31 December, per cent |
|---|---:|---:|---:|
| 2021 | 1,096,324 | 227,303 | 20.73 |
| 2022 | 1,047,521 | 83,620 | 7.98 |
| 2023 | 1,288,601 | 335,802 | 26.06 |
| 2024 | 1,511,641 | 507,391 | 33.57 |
| 2025 | 1,305,314 | 232,738 | 17.83 |
| 2026, truncated at the vintage | 412,483 | 0 | 0.00 |

Between 7.98 and 33.57 per cent of a year's closures are dated onto a single day, and the share varies more than fourfold across five consecutive years. The largest single day in the panel carries 507,391 closures. Neither figure is a verdict and no cell of the envelope is deleted because of them. They are the most plausible mechanism behind the envelope's width at the three-year window, and they mean that a window boundary in this design is an out-of-time displacement as well as a date: a claim about a period is partly a claim about the vintage that recorded it.

## 6 Discussion

### 6.1 What a certification register can and cannot buy

The attraction of GASPAR is that certification is a legal act rather than a modelled exposure, so the treatment is dated, national and unambiguous. That attraction survives. What does not survive is the inference it appears to license.

Three properties of the register work against it, and all three are measured above rather than argued. Certification is requested by the commune and granted on a severity finding, so exposure is selected on damage. Ever-certification is near-universal, at 88.08 per cent of establishments after forty-four years, so there is no untreated population to compare against and the residual that exists is metropolitan and unrepresentative. And the refusal record, which would supply the margin that breaks the selection, is not published. A certification register is therefore an excellent instrument for locating compensated events and a poor one for identifying their effects, and a study that wants the second needs the intensity and floodplain resolution the neighbouring French work uses [7], not the legal act.

### 6.2 Reading the seat-join result against the address literature

The published address-artefact results find monotone understatement: losses understated by up to 70 per cent and portfolio value at risk by a factor of three to five and a half when headquarters proxies replace geolocated assets [10], and aggregate losses higher at establishment level than at headquarter level [6]. Those are statements about exposure and modelled loss, and they are not in tension with what we find, because we measure something else: whether the seat address, having reassigned a tenth of the sample, then moves an estimate by more than the reassignment alone would.

It does not, and the honest lesson is about how the address problem should be reported. A study that computes an estimate under one address convention and another under a different one, and reports their difference as a bias, is reporting a quantity whose expected size is set by the share of firms reassigned. Unless the difference is tested against the reassignment null, as in Section 5.2, it is not evidence that the address concept matters, only that the samples differ. That test is cheap, it needs only the register's own misassignment share, and it should accompany any such comparison. Where a register carries only the seat address, as the United Kingdom's does [12], the useful reported quantity is the reassignment share itself, which is Table 3.

### 6.3 Why the envelope changes what may be written

The six-cell grid in Table 5 is a real result about six cells. It is not a bound over specifications, and until the space was derived from the source there was no way to know how far short it fell. The answer is a long way: the true range is about eleven times wider than the grid and about twice as wide as the fully matched sub-space of 192 cells, and 68 of the 768 cells exceed the reference that the six-cell verdict cleared.

Two things follow for practice. The first is procedural. A robustness table is a claim about a set of cells and should be labelled as one, and where a bound over specifications is wanted, the space should be derived from the estimation code rather than written down by the person who wants the bound. Deriving it is mechanical, and it is not permissive: the derivation refused this check four times before it ran, twice on constructs its extractors could not resolve, once on a dismissal reason it judged too short to be a judgement, and once on four varying constructs in the source that were claimed by no dimension. The second is substantive for this paper. The closure margin cannot be reported as a bounded null across specifications; it can be reported as a bounded null on six named cells, alongside an envelope that says the specification and not the disaster sets the answer.

### 6.4 What the design cannot claim

Five limits bind and are stated rather than buried.

Altitude. No number here is a causal effect of disaster, because certification is selected on damage and the refusal margin is not published.

Coarseness. Commune-level certification against establishment-level outcomes cannot resolve within-commune exposure, and near-universal ever-certification forbids any treated-versus-never framing.

Depth. BODACC portal depth begins in 2008, so the register's forty-four-year span supports the certification descriptives and the closure margin but not a multi-decade insolvency census.

One vintage. There is one SIRENE stock, one GASPAR export and one BODACC window on disk, so no cell of the derived space varies the vintage. Section 5.5 measures what that vintage displacement costs, in recorded establishment closures by year and in the 31 December bulk-dating convention, and it cannot be removed without a second download at a later date.

Reach. The seat-join result is measured on one estimand, in one register, in one country. The mechanism, that two address conventions differ mainly by reassigning a fixed share of rows, is general; the magnitude is not.

### 6.5 What was dropped, and the three different reasons

We separate three things that are commonly run together, because they are different findings.

One claim was overturned by an attack that passed both of its controls: K1, the misassignment share stated with a floor under both of its halves. The x half fails on the flood-2022 cohort at 2.730 per cent against a 3 per cent floor, and Table 3 replaces the claim with the enumerated band.

One claim was dropped for want of an admissible test: the insolvency null. Its attack failed its own claim-true control, because the survival boundary had been fixed at an observed interval endpoint that a procedure designed to widen intervals cannot clear. Under the protocol the attack is deleted and the claim goes with it, with no further round. The insolvency arm of this paper is retired accordingly, and its numbers are archived as carrying no verdict rather than quoted.

One thing is not sourceable, which is not the same as withdrawn: the refusal margin. The eight GASPAR member files carry grants only, with no decision, refusal or non-recognition field, re-pinned twice against the frozen vintage. That is a statement about what the register publishes. It was never claimed and therefore was never retracted, and recording it as a withdrawal would misdescribe both.

## 7 Conclusion

We built and release the first open three-register join of French disaster certification: 247,701 GASPAR CatNat acts, a 22,294,044-row alive-window establishment universe carrying both the legal-seat and the physical-establishment address, and 242,120 deduplicated BODACC opening judgments, frozen as panel uk41-panel-1.0.0 from 1.31 GB of open data with no account required at any source.

What the linkage measures well is its own geometry. The seat commune differs from the establishment commune for 10.469 to 11.336 per cent of exposed rows and lies inside the control set for 2.730 to 4.077 per cent of them, as bands over an enumerated twelve-cell grid, and 19.512 per cent of exposed rows belong to firms spanning several communes which contribute 32.342 per cent of the events.

What it measures, and finds absent, is information in the seat address. Permuting destination communes at random across the same 45,530 misassigned rows reproduces 89.5 per cent of the seat-versus-establishment discrepancy, and the discrepancy covers zero in three cohorts of three. The address convention reassigns; on this estimand it does not inform.

And what it can only bound is the closure margin, which on the six cells its own attack examined runs from -2.4547 to +2.1838 per 1,000 and over the derived 768-cell specification space runs from -24.9817 to +25.3755. The star that a conventional robustness section would have walked reaches 13 of those cells and would have understated the top of the range by 24.5439. That gap, and not any of the disaster estimates it contains, is the transferable result: a robustness grid is a claim about the cells in it, and the space should be derived from the code rather than chosen by the author who needs the bound.

## References

[1] Republique francaise (1982). Loi n. 82-600 du 13 juillet 1982 relative a l'indemnisation des victimes de catastrophes naturelles. Journal Officiel de la Republique francaise, 14 July 1982. https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006068755/

[2] Ministere de la Transition ecologique (2026). Base GASPAR: arretes de catastrophe naturelle, via Georisques. Bulk export gaspar.zip, vintage 2026-07-08. Licence Ouverte (Etalab). https://files.georisques.fr/GASPAR/gaspar.zip

[3] Republique francaise. Code des assurances, articles L125-1 et seq. (regime d'assurance des catastrophes naturelles). https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006073984/

[4] Caisse Centrale de Reassurance (2025). Les catastrophes naturelles en France: bilan 1982-2025, 11th annual edition. CCR, Paris. https://www.ccr.fr/les-catastrophes-naturelles-en-france-bilan-1982-2025/

[5] Cour des comptes (2026). L'assurance des catastrophes naturelles: un enjeu de soutenabilite financiere. Cour des comptes, Paris. https://www.ccomptes.fr/fr/publications/lassurance-des-catastrophes-naturelles-un-enjeu-de-soutenabilite-financiere

[6] de l'Estoile, E., Kerdelhue, L., and Verdier, T. (2025). Container or Content: from Flood Hazards on Firms' Physical Assets to Credit Risks. Banque de France Working Paper No. 1022. (Title, authors, abstract, keywords and JEL codes verified via IDEAS/RePEc and EconPapers.)

[7] Berardi, N., Vertier, P., Zapha, C., Malhaire, E., and Tapin, J. (2026). The Impact of Floods on Firm Performance and Relocation. Banque de France Working Paper No. 1047. (Abstract verified via IDEAS/RePEc and EconPapers; the publisher page and PDF returned HTTP 403 at the time of writing, so the full text is unverified.)

[8] Institut national de la statistique et des etudes economiques (INSEE) (2026). Base SIRENE des entreprises et de leurs etablissements: StockEtablissement and StockUniteLegale, stock of 2026-07-01, via data.gouv.fr. Etalab open licence. https://www.data.gouv.fr/fr/datasets/base-sirene-des-entreprises-et-de-leurs-etablissements-siren-siret/

[9] Direction de l'information legale et administrative (DILA) (2026). BODACC annonces commerciales, familleavis collective (procedures collectives), parutions 2021-2025, via the OpenDataSoft portal. Licence Ouverte 2.0. https://bodacc-datadila.opendatasoft.com/explore/dataset/annonces-commerciales/

[10] Bressan, G., Duranovic, A., Monasterolo, I., and Battiston, S. (2024). Asset-level assessment of climate physical risk matters for adaptation finance. Nature Communications, 15, article 5371. DOI 10.1038/s41467-024-48820-1.

[11] Addoum, J. M., Ng, D. T., and Ortiz-Bobea, A. (2020). Temperature Shocks and Establishment Sales. The Review of Financial Studies, 33(3), 1331-1366. DOI 10.1093/rfs/hhz126.

[12] Zhane, K. (2026). The registered-address artefact in firm-level exposure attribution. Working paper, this programme.

[13] Ai, L., and Gao, L. S. (2023). Firm-level risk of climate change: Evidence from climate disasters. Global Finance Journal, 55 (Issue C), article 100805. DOI 10.1016/j.gfj.2022.100805.

[14] Cole, M. A., Elliott, R. J. R., Okubo, T., and Strobl, E. (2019). Natural disasters and spatial heterogeneity in damages: the birth, life and death of manufacturing plants. Journal of Economic Geography, 19(2), 373-408. DOI 10.1093/jeg/lbx037.

[15] Basker, E., and Miranda, J. (2018). Taken by storm: business financing and survival in the aftermath of Hurricane Katrina. Journal of Economic Geography, 18(6), 1285-1313. DOI 10.1093/jeg/lbx023.

[16] Poontirakul, P., Brown, C., Seville, E., Vargo, J., and Noy, I. (2017). Insurance as a Double-Edged Sword: Quantitative Evidence from the 2011 Christchurch Earthquake. The Geneva Papers on Risk and Insurance - Issues and Practice, 42(4), 609-632. DOI 10.1057/s41288-017-0067-y.

[17] Rehse, D., Riordan, R., Rottke, N., and Zietz, J. (2019). The effects of uncertainty on market liquidity: Evidence from Hurricane Sandy. Journal of Financial Economics, 134(2), 318-332. DOI 10.1016/j.jfineco.2019.04.006.

## Appendix

### A. Reproduction

The analysis runs as deterministic scripts with SEED = 0, executed in order: the Stage-0 gate; the BODACC 2021 to 2025 opening-event build; five supplementary SIRENE columns at census scale, fetched by 1,060 HTTP range requests over 279,488,238 bytes; the frozen three-register panel uk41-panel-1.0.0; the four round-two attack scripts; the specification envelope; and the vintage audit. Machine-readable outputs are written to the project results files, which are the single source of truth for every number reported above. The envelope reproduces the frozen base cell of Table 5 to an absolute difference of 0.000e+00 on the point estimate and on both interval endpoints.

### B. Panel construction counts

The universe of 22,294,044 establishment rows is drawn from the 43,700,154-row establishment census by excluding rows with no commune code (367,493), missing creation date (3,417,249), a closure date missing (1) or after the vintage (525), and rows closed before 2021 or created after 2025 (17,620,842). Missing creation dates affect 7.84 per cent of census rows; every such row is a closed establishment, with a median closure date of 1988-12-19, and only 64 are alive at the window start. 78.26 per cent of rows carry an activity code under NAF revision 2 and 21.74 per cent fall in the residual section X. The universe spans 35,180 communes; the primary control is the 22,910 with no CatNat act of any peril over 2021 to 2025; 12,271 communes are certified for some peril over the same period.

### C. The derived specification space

Seven dimensions, read off the pipeline source by static inspection: the calendar window (five levels, from the window map in the shared library), the join concept (two levels, from the exposure-column loop), the cohort (three levels, from the cohort loop), the clean-versus-all commune rule (two levels, from the keyword argument), the control set (three levels, from the control-set literal), the outcome definition (two levels, from the outcome literal) and the matching rung (four levels, from the ladder loop). The product is 1,440 cells. The pre-period-window rule excludes 576 as out of universe and the department-purge floor excludes 96 as degenerate, leaving 768 admissible cells, all evaluated. Sixty-five further varying constructs were found by the audit across the four inspected sources and each is dismissed with a written reason in the check script. The space is a lower bound on the true specification space: nothing outside the four inspected sources is visible to it, and the age and commune-size band edges are continuous parameters enumerated only at the values the code names.

### D. Refusal observability

The refused-certification margin was re-pinned against the frozen GASPAR vintage (sha256 1a97380eae6842658c44a5ae07c569f3d06ea8086973501f210b788317ebfbe8). The eight member files scanned carry certification grants only; none has a decision, refusal or non-recognition field, and no refusals dataset was found in the open catalogue. A Journal Officiel annex text-mining route, in which the arrete texts list non-recognised communes, is recorded as an unverified future direction and is not promised here.
