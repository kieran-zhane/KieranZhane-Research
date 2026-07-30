# Which Address Is the Firm At? The Seat versus Establishment Wedge in Physical-Risk Measurement, and a Precise Null on Insolvency after Certified Flood in France
Target journal: Journal of Financial Stability (ladder: Journal of Banking and Finance, then Global Environmental Change; on the measurement reframing adopted here the address-artefact ladder inherited from the programme's W3R-5 arm, Data and Policy, then Journal of Business and Economic Statistics, then Economics Letters, is the better-matched destination, and Section 6.5 records why)
Manuscript type: Full-length research article
Status: Draft, written to its realised outcome. The pre-specified substantive statistic was attacked first and overturned to a precise null; the measurement arm is the contribution. Every figure is produced by a deterministic seeded pipeline on three open French public registers and is frozen in the project results file. Four pre-submission items remain open and are listed in Section 6.5.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

France certifies natural catastrophes by legal act: since 1982 every commune-level recognition (arrete de catastrophe naturelle) triggers a mandatory and universal compensation regime. We release the first open three-register build of that system, joining 247,701 GASPAR certification acts to the SIRENE establishment census and to the BODACC insolvency record: 22,294,044 establishments alive over 2021 to 2025, 242,120 deduplicated opening judgments, frozen as panel uk41-panel-1.0.0 from 1.31 GB of open data requiring no account anywhere. The pre-specified statistic was the excess establishment insolvency-opening rate in the two years after 2023 flood certification, attacked first on certification endogeneity and on the address join. It was overturned. The raw excess of +0.18 per 1,000 is removed by sector, age and commune-size matching to -0.04 per 1,000 (95 per cent confidence interval -0.70 to +0.58; rate ratio 0.995), against a minimum detectable excess of 0.43 per 1,000, with a clean pre-period placebo (+0.09) and a difference-in-differences of -0.13 (-0.62 to +0.32). The largest defensible positive cut, +0.48 per 1,000 (-0.11 to +0.98), still spans zero. The durable contribution is measurement. SIRENE carries the legal seat and the physical establishment address for the same firms, so the identical matched estimand is computed twice inside one register. It moves by at least 0.32 per 1,000 across three cohorts, three quarters of the design's own minimum detectable effect: the flood null becomes a spurious protective -0.36, the flood-2022 sign flips, and the drought estimate inflates by 73 per cent. The two joins' intervals overlap, so the wedge displaces the point estimate rather than differing significantly.

## 1 Introduction

France runs the oldest and most complete state disaster-certification register in the world. Since the law of 13 July 1982 established the regime for the indemnification of victims of natural catastrophes [1], every commune-level recognition of a natural catastrophe (an arrete de catastrophe naturelle, hereafter a CatNat act) is a dated legal act, archived in the open GASPAR base and administered through Georisques [2]. Certification is not a statistic. It is the legal trigger for compensation under the mandatory CatNat regime codified in the Code des assurances [3], under which every property and business-interruption policy in the country carries catastrophe cover by law and a state-reinsured fund, the Caisse Centrale de Reassurance, stands behind the private insurers [4]. When a commune is certified for flood or drought, firms located in it acquire a legal right to indemnification that firms in an uncertified commune, or in almost any other jurisdiction, do not have. The regime is also under active fiscal strain: clay-shrinkage subsidence after drought is now roughly a third of property indemnification and rising, and the sustainability of the scheme is a live question for the French public finances [5].

That institutional fact makes France the natural place to ask a question the physical-risk-and-credit literature has struggled to answer at census scale: once compensation is universal by law, does a certified disaster still leave a measurable footprint in firm failure? The question matters for financial stability because the supervisory models now being built to propagate flood exposure into probability of default and loss given default are calibrated on the presumption that physical shocks translate into realised distress [6]. It also matters because the most directly comparable French evidence points the other way: recent work on French firms' exact locations against commune-level administrative flood data over 2004 to 2024 reports that survival falls by about 2 per cent and sales by about 8 per cent for up to five years after a flood, with the effects driven by intense, week-long events and attenuating spillovers into neighbouring communes [7]. Any census-scale null on French flood must be written against that finding, not around it, and Section 6.2 does exactly that.

France also publishes what most jurisdictions, including the United Kingdom, cannot. Its firm register, SIRENE, retains closed establishments with their cessation state rather than deleting them, so a census-scale survival design is possible without a proprietary panel [8]. Its insolvency event record, BODACC, publishes every collective-procedure judgment (liquidation, receivership, safeguard) as an open dated notice keyed to the debtor's registration number [9]. And, load-bearing for this paper, SIRENE records two distinct addresses for every firm inside one register: the legal seat (siege) of the parent legal unit, and the physical address of each establishment (etablissement).

That second fact is the paper's subject. Where a firm is placed on a hazard map is a data-construction choice, and a growing body of work shows the choice is not innocuous. Asset-level physical-risk assessment finds investor losses understated by up to 70 per cent, and portfolio value at risk understated by a factor of three to five and a half, when headquarters coordinates stand in for productive assets [10]; establishment-level temperature exposures behave differently from firm-level aggregates, and the aggregation is argued to be why earlier firm-level studies found weak temperature-performance relationships [11]. This programme's own prior work reached the same conclusion by inference across two registers, because the United Kingdom's company register carries only the registered office and the physical-site test could not be run inside it [12]. France can run that test directly. The same build that produces the substantive estimate produces it a second time on the other address concept, on the same firms, with the same matching and the same inference, so the address-join artefact is measured rather than argued.

We report the following, and the order is deliberate because the pre-specified substantive statistic was overturned and the measurement arm is what survives.

First, the artefact. We release the first open three-register build of French disaster certification: 247,701 CatNat acts at commune by peril by episode grain, the 43,700,154-row SIRENE establishment census reduced to a 22,294,044-row alive-window universe carrying both address concepts, and 769,512 BODACC collective-procedure notices reduced to 242,120 deduplicated opening judgments, frozen as panel uk41-panel-1.0.0. The build uses 1.31 GB of open data, requires no account at any source, and covers the establishment census including micro-firms and non-filing entities that balance-sheet samples exclude. The outcome is a court event, an opening judgment, not panel attrition.

Second, the pre-specified statistic and its attack outcome. The excess establishment-level insolvency-opening rate in the two years after 2023 flood certification is 8.61 per 1,000 among exposed establishments against a sector, age and commune-size matched control rate of 8.65, an excess of -0.04 per 1,000 (95 per cent confidence interval -0.70 to +0.58) on 3,160 openings across 367,048 establishments, against a minimum detectable excess of 0.43 per 1,000. The raw excess of +0.18 per 1,000 is killed by the compositional match, and the null is confirmed by a clean pre-period placebo (+0.09 per 1,000 in 2021 to 2022, before the event) and a difference-in-differences of -0.13 per 1,000 (-0.62 to +0.32). The attack outcome is OVERTURNED, and the honest reading is a precise null: the design can exclude an excess of half a case per thousand and finds essentially zero.

Third, the measurement finding, which is the first-class result. Estimated on the legal-seat commune rather than the physical establishment commune, on the same firms with the same matching, the identical estimand moves by at least 0.32 per 1,000 in absolute size, stable across three cohorts, which is 0.75, 0.86 and 1.85 times each cohort's own minimum detectable effect. The displacement is not a monotone attenuation. For flood-2023 a null of -0.04 becomes a spurious protective -0.36, about eight times the magnitude; for flood-2022 the sign flips, from +0.18 on the physical join to -0.16 on the seat join; for drought-2022 the seat join inflates a significant positive by 73 per cent (+0.44 to +0.76) and widens its interval past significance. A register that carries only the registered seat, as the United Kingdom's Companies House does, would here have reported certified flooding as protective. We state plainly that the two joins' confidence intervals overlap heavily, so the wedge is a displacement of the point estimate benchmarked against the design's own resolution, not a statistically significant difference between two estimators.

Fourth, three supporting results. The one peril with a significant cross-sectional excess, drought subsidence (+0.44 per 1,000, +0.08 to +0.87, on 2.22 million establishments), weakens to a marginal difference-in-differences of +0.27 (-0.02 to +0.57) under the same placebo and is carried as suggestive, not established. The broader administrative-closure margin agrees with the insolvency null (-2.46 per 1,000, -7.17 to +1.87). And the certification clock lags the event start by a median of 33 days for the 773 flood-2023 acts, which bounds the timing artefact: immaterial at a two-year horizon, first-order below roughly one year.

We are explicit about altitude from the outset. Every number here is failure after certified events on the compensated-event population, never the causal effect of disasters. Certification requires a commune request and a severity finding, so exposure is selected on damage, and the refusal margin that would break the selection is not in the open register (grants only, confirmed at the gate and re-pinned against the frozen vintage). The paper is therefore a measurement paper: an artefact, a wedge measured on a policy-relevant estimand, and a confronted null.

## 2 Related work and position

### 2.1 The substantive arm is occupied, and the nearest neighbour predicts our null

We state this without softening, because an earlier draft of this work claimed the ex post realised-outcome census on the French certification register was unoccupied and that claim is false. Berardi and co-authors combine French firms' financial information and exact location with commune-level administrative flood data over 2004 to 2024 and report that for firms in municipalities hit by a flood, survival chances drop by about 2 per cent and sales by about 8 per cent, for up to five years, with the effects driven by intense floods lasting at least one week, larger inside the one-in-one-hundred-year floodplain, and present but attenuating for floods in neighbouring municipalities [7]. That study occupies the substantive arm of the present design, on the same country and the same peril, and it reports a positive survival effect where we report a precise null.

It also supplies the referee's explanation for our null, and we treat that as an obligation rather than a threat. Two of its mechanism findings mechanically predict a null in a design of the present shape. Intensity dilution: if effects live only in intense, week-long events, then pooling all 773 flood-2023 certification acts into a binary commune-level treatment averages the responsive events with the unresponsive ones. Control contamination: if certified communes spill over into their neighbours with magnitudes attenuating in distance, then a control set defined as communes with no CatNat act over 2021 to 2025 contains partly treated units, and the estimated excess is biased toward zero. Section 6.2 works through both, together with horizon and population, with the numbers the pipeline can supply and an explicit statement of the cuts that are computable from data already downloaded but not yet run.

### 2.2 The address problem is partly occupied, including in France and on this peril

The second nearest neighbour is the Banque de France study of flood hazard on firms' physical assets and its propagation to credit risk [6]. Its abstract makes two statements that bear directly on the present reframing: that aggregate economic losses at the establishment level appear much higher than at the headquarter level, and that current French insurance schemes reduce flood vulnerability for firms and limit the amplification of vulnerability through the banking system. So the establishment-versus-headquarter contrast has already been made in France, on flood, in the credit-risk channel, and the insurance-mutes-the-shock reading that our null is naturally read as supporting has already been asserted, as a modelled conclusion, by the same institution.

Beyond France, the flagship result that the address you use changes the answer is published: asset-level assessment of physical climate risk understates investor losses by up to 70 per cent and portfolio value at risk by a factor of three to five and a half when headquarters proxies are used instead of geolocated productive assets [10]. And the specific rhetorical move that the unit of address attribution changes an estimated relationship, not merely a measured exposure, is already in a top finance journal: establishment-level temperature exposures behave differently from firm-level aggregates, and the aggregation to headquarters is offered as the explanation for weak firm-level results in earlier work [11]. A related strand treats headquarters-versus-subsidiary geography as an empirical object in its own right and finds that geographic dispersion raises rather than diversifies climate exposure [13]. We cannot claim the move as new.

### 2.3 Establishment-level disaster survival is an old genre

Nor is establishment-level disaster survival analysis new. Geocoded plant-level survival, performance and entry around the 1995 Kobe earthquake, using building-level damage surveys, established within-area exposure resolution as the standard for the genre [14]. Establishment-level administrative-census survival after Hurricane Katrina, on the Longitudinal Business Database and the Economic Census, with the financing channel as the mechanism, is the canonical large-register precedent [15]. The present design is a census-scale analogue with a coarser treatment (commune-level certification rather than building-level damage), and it must be positioned against both: same unit, comparable scale, different register class, namely a legal certification that is itself the compensation trigger and a universal compensation mandate behind it.

Finally, the mechanism our null is most naturally read as evidence for, that compensation holds firms in place, has itself been tested and found weak. Work on business-interruption insurance and firm survival after the 2011 Christchurch earthquake finds only weak and largely statistically insignificant evidence of a survival benefit [16]. That result tempers our interpretation rather than supporting it, and Section 6.1 says so. We also retain, but demote, the Hurricane Sandy market-liquidity study [17], which is correctly cited in the physical-risk literature but is not a disasters-and-firm-failure paper and cannot carry that paragraph alone.

### 2.4 The defensible delta, stated narrowly enough to hold

Three claims survive the neighbours above, in descending order of strength.

The first is the within-register wedge measured on an estimand and benchmarked against the design's own resolution. Every verified neighbour measures the address problem on exposure or on simulated loss: counts of assets, aggregate modelled damage [6], portfolio value at risk [10], or sales elasticities compared across two different samples [11]. To our knowledge no published work computes the identical matched estimand twice on the same firms inside one register and reports the wedge as a signed quantity against that design's minimum detectable effect. The wedge here is +0.32 to +0.34 per 1,000 for the two flood cohorts and -0.32 for drought, and it sits at 0.75, 0.86 and 1.85 times the respective cohort's minimum detectable effect. That is a calibration statement a register-design researcher can use directly: the address-join choice is not a nuisance term to be signed away, it is of the order of the smallest effect the census can detect.

The second is sign inversion rather than attenuation. Both of the closest address-problem neighbours find monotone understatement at the headquarters level [6][10]. We find something qualitatively different: the seat join turns a null into a spurious protective estimate, flips the sign for flood-2022, and inflates the drought positive by 73 per cent while widening it past significance. Non-monotone, direction-dependent distortion of a policy-relevant estimate is the defensible new claim; granularity matters is not. It also carries the paper's one genuinely novel policy sentence: a register that carries only the registered seat address would here have reported certified flooding as protective.

The third is the artefact and the population it covers. The released build (247,701 CatNat acts, 22,294,044 alive-window establishments, 242,120 deduplicated BODACC opening events, frozen panel uk41-panel-1.0.0, 1.31 GB of open data, no account anywhere) is a deliverable in its own right and no verified neighbour has released one. It covers the establishment census including micro-firms and non-filing entities, which balance-sheet samples of the type used in the nearest substantive neighbour exclude [7], and its outcome is a court event rather than panel attrition. Full census, legal-insolvency outcome, open and reproducible: that combination is the artefact's selling point.

### 2.5 What we do not claim, and the state of the search

We do not claim priority for measuring realised French firm outcomes against administrative flood records [7]; for the establishment-versus-headquarter contrast in France [6]; for the general finding that address choice changes physical-risk answers [10][11]; for establishment-level disaster survival analysis [14][15]; or for the reading that insurance mutes the shock [6]. The claim is the narrow one in Section 2.4.

The programme's binding French-language nearest-neighbour sweep was executed but is not exhaustive, and we say so. The sweep ran through Crossref, OpenAlex, IDEAS/RePEc and EconPapers plus general web search; the Banque de France publisher pages and the working-paper PDF for reference [7] returned HTTP 403, so its abstract is verified and its full text is not; the French national thesis repository returned an access-control block; and Cairn, Persee and Google Scholar were not reachable in the session. Two consequences are recorded as pre-submission obligations in Section 6.5: obtaining the full text of [7] to establish whether it uses GASPAR CatNat arretes specifically and whether it addresses the seat-versus-establishment address concept, and verifying the bibliographic record of [16].

## 3 Data

### 3.1 Three open registers, no account

The build uses three open French public registers, none of which requires registration, an account, or the circumvention of any wall. Provenance, byte counts, vintages and licences are in Table 1 and in the project data manifest, which also carries the sha256 digest of every downloaded file. Total network usage was 1,313,708,569 bytes (1.31 GB) against a self-imposed 2 GB cap, achieved by reading the large SIRENE parquet files through HTTP range requests over selected columns rather than downloading them whole (1,060 range requests for the five supplementary establishment columns alone).

Table 1. Data provenance. All sources open, no registration. Retrieval 2026-07-23 (GASPAR, SIRENE, BODACC 2024) and 2026-07-24 (BODACC 2021 to 2023 and 2025, SIRENE supplementary columns).

| register | source and publisher | vintage | licence | coverage used | access and bytes |
|---|---|---|---|---|---|
| GASPAR CatNat acts | files.georisques.fr, Ministere de la Transition ecologique [2] | 2026-07-08 | Licence Ouverte (Etalab) | 247,701 certification acts, 34,699 communes, event starts 1982-08-15 to 2026-05-09 | gaspar.zip, 9,621,641 bytes, full download |
| SIRENE StockEtablissement | static.data.gouv.fr, INSEE [8] | 2026-07-01 | Etalab open licence | 43,700,154 establishment rows (26,903,164 closed, 16,796,990 active); both address concepts | parquet range reads, 385,811,015 plus 279,488,238 bytes fetched of 2,193,088,813 remote |
| SIRENE StockUniteLegale | static.data.gouv.fr, INSEE [8] | 2026-07-01 | Etalab open licence | 29,803,585 legal units with administrative state | parquet range reads, 192,375,842 bytes fetched of 700,520,520 remote |
| BODACC procedures collectives | bodacc-datadila.opendatasoft.com, DILA [9] | parutions 2021 to 2025 | Licence Ouverte 2.0 | 769,512 collective-procedure notices, 242,120 deduplicated opening events | five CSV exports, 446,411,833 bytes, full download |

### 3.2 French field names and their translation

The registers publish French field and category names, which are kept verbatim in the pipeline and in this paper to preserve traceability to the source. Table 2 maps the load-bearing fields to English. Two field names carry the paper's central distinction: codeCommuneEtablissement is the INSEE commune code of an establishment's own physical address, whereas the siege (legal seat) is the establishment flagged etablissementSiege true, whose commune is the parent legal unit's registered-office commune. The address-artefact arm is the contrast between joining on the former and joining on the latter.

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
| SIRENE etab | trancheEffectifsEtablissement | employment size band |
| SIRENE UL | etatAdministratifUniteLegale | administrative state: A active, C ceased |
| BODACC | familleavis = collective | collective-procedure (insolvency) family |
| BODACC | registre | RCS registration string containing the debtor SIREN |
| BODACC | jugement (nature, date) | judgment nature and judgment date |

Peril labels are kept in French in the pipeline and translated here: Inondations et/ou Coulees de Boue (floods and mudflows), Secheresse (drought, clay-shrinkage subsidence), Mouvement de Terrain (ground movement), Tempete (storm), plus the smaller classes of wave action, landslide, snow load, groundwater flooding, hail, earthquake and collapse. Judgment natures translate as jugement d'ouverture de liquidation judiciaire (opening of judicial liquidation), redressement judiciaire (receivership), sauvegarde (safeguard) and cloture pour insuffisance d'actif (closure for insufficiency of assets, which is a terminal rather than an opening event and is excluded from the outcome).

### 3.3 The certification register and its perils

The GASPAR export parses to 247,701 certification acts at commune by peril by episode grain, covering 34,699 communes with at least one act over the full forty-four-year register. Two perils dominate and are the classes the design uses: floods and mudflows (139,788 acts) and drought subsidence (43,570 acts), with ground movement (31,742) and storm (16,025) behind them. Drought is the fastest-growing compensated peril and the one the fiscal debate turns on [5]. Over 2021 to 2025 the register certifies 12,271 communes.

Near-universal ever-certification is the defining constraint of this register and it is measured, not assumed. After forty-four years, 88.08 per cent of French establishments sit in a commune that has ever had a CatNat act of some peril, and 92.88 per cent of matched 2024 insolvency debtors have at least one establishment in an ever-certified commune. This forbids any treated-versus-never-treated framing, because the never-treated set is a tiny and unrepresentative residual; Section 5.3 shows exactly what happens when it is used anyway. Identification therefore runs on event timing, peril and calendar cohort, never on ever-treatment status.

The certification clock is long-tailed. Across the whole register the arrete signature lags the event start by a median of 40 days, with an interquartile range of 4 to 156 days and a 95th percentile of 808 days. For the 773 flood-2023 acts specifically the median lag is 33 days.

### 3.4 The insolvency record and its depth

BODACC collective-procedure notices for parutions 2021 to 2025 total 769,512, of which 765,983 are substantive announcements and the remainder rectifications (2,977) and cancellations (552); 99.54 per cent are initial notices. Of the initial notices, 93.13 per cent carry a parsable 9-digit SIREN in the registre field; the remainder are disproportionately natural persons trading without a printed registration, so the estimand is registered-entity insolvency. Notices are classified into opening judgments and deduplicated to 242,120 opening events dated by the judgment date: 165,515 liquidation openings, 68,280 receivership openings, 6,249 safeguard openings and 2,076 other openings. Opening counts by judgment year run 26,054 (2021), 39,033 (2022), 52,974 (2023), 62,048 (2024) and 61,495 (2025).

Portal depth begins in 2008, not 1982, so the insolvency margin is a 2021 to 2025 object and the pre-2008 register supports only the closure margin. This demotion was fixed at the gate before the build, and it is a scope limit rather than a design choice. The join itself is near-perfect: at the gate, 99.98 per cent of unique 2024 debtor SIRENs matched to a SIRENE legal unit and 99.98 per cent to at least one establishment row.

### 3.5 The frozen panel

The analysis runs on a single frozen panel, uk41-panel-1.0.0, built from the SIRENE stock of 2026-07-01, the GASPAR vintage of 2026-07-08 and the BODACC window of 2021 to 2025. The universe is the 22,294,044 establishment rows alive at the start of the observation window, drawn from the 43,700,154-row census by excluding rows with no commune code (367,493), missing creation date (3,417,249), a closure date missing or after the vintage (526 in total), and rows closed before 2021 or created after 2025 (17,620,842). Each surviving row carries both address concepts, its NAF activity section, an age band, a commune-size band, and up to four dated parent-SIREN opening events (the maximum observed is five; two openings beyond the fourth are dropped across the whole universe). 328,099 universe rows carry at least one opening event. The siege attach is near-complete: 0.17 per cent of universe rows lack a siege commune, against 29,417,328 SIRENs with a siege commune in the census. The universe spans 35,180 communes, and the primary control set is the 22,910 of them with no CatNat act of any peril over 2021 to 2025.

Cohorts are calendar-anchored. The flood-2023 cohort is the 1,480 communes with a flood act starting in 2023 (event starts 2023-01-08 to 2023-12-31), of which 845 are clean, meaning no other CatNat act in the two years before certification; 35 per cent of the 1,480 are post-contaminated by a later act and are excluded from the clean cut. The flood-2022 cohort has 749 communes (509 clean, 22.96 per cent post-contaminated) and the drought-2022 cohort 6,903 communes (4,813 clean, 15.92 per cent post-contaminated), defined identically.

Refused-certification observability was re-pinned against the frozen GASPAR vintage (sha256 1a97380e...). The eight member files carry certification grants only; none has a decision, refusal or non-recognition field, and a catalogue search surfaced no refusals dataset. The refusal quasi-experiment therefore stays cut, exactly as pre-specified at the gate, and no causal-refusal design is claimed anywhere in this paper. A Journal Officiel annex text-mining route (the arrete texts list non-recognised communes) is recorded as an unverified future direction and is not promised.

## 4 Method

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed in the estimation script before any attack was run. It is the establishment-level excess insolvency-opening rate in the two years after the 2023 flood-certification year, among establishments physically located in clean flood-2023 communes, versus the sector by age by commune-size cell-matched rate among establishments in the primary control communes, computed on the physical establishment commune (the etablissement join). The outcome for an establishment is an indicator that its parent legal unit has a BODACC opening judgment dated inside the post window, conditional on the establishment being alive at the window start.

Let $E$ index exposed establishments and $C$ index control establishments. For establishment $j$, let $y_j \in \{0,1\}$ indicate a parent-SIREN opening judgment inside the window. The exposed rate is

$$ \hat p_1 = \frac{1}{|E|} \sum_{j \in E} y_j .$$

The control rate is direct-standardised to the exposed distribution over cells $c$ defined by the cross of NAF activity section, age band and commune-size band:

$$ \hat p_0 = \sum_{c \in \mathcal{C}} w_c^{E}\, \bar y_c^{C}, \qquad w_c^{E} = \frac{|E_c|}{|E|}, \qquad \bar y_c^{C} = \frac{1}{|C_c|}\sum_{j \in C_c} y_j ,$$

where $w_c^{E}$ is the exposed share in cell $c$ and $\bar y_c^{C}$ the control rate in that cell. The reported statistics are the excess and the rate ratio,

$$ \Delta = \hat p_1 - \hat p_0, \qquad \mathrm{RR} = \hat p_1 / \hat p_0 ,$$

expressed per 1,000 establishments. Matching proceeds up a fixed ladder: S0 raw (no matching, one cell), S1 commune size only (4 cells), S2 sector and size (80 cells), S3 sector, age and size (310 cells), which is the pre-specified specification. Cell coverage is complete on the headline cut, so no exposed establishment is dropped for an empty control cell.

Because the outcome is a legal-unit event attributed to each of the firm's establishments, the establishment-level rate is establishment-weighted firm failure. This is the correct unit for the address question, which is precisely a question about which establishment address carries the exposure, and it is stated as such rather than presented as an establishment-specific failure probability.

### 4.2 The two pre-specified confounds, attacked first

Two confounds were named before any construction defence, as the programme protocol requires.

Confound one is certification endogeneity. Certified communes are selected on damage and differ systematically, being more often coastal, flood-prone and economically distinct, so a raw cross-commune contrast is uninformative. The compositional half of the attack is the matching ladder of Section 4.1. The baseline-propensity half is a difference-in-differences on a fixed pre window (2021 to 2022) and post window (2023 to 2024) common to exposed and control:

$$ \Delta^{\mathrm{DiD}} = \big(\hat p_1^{\mathrm{post}} - \hat p_0^{\mathrm{post}}\big) - \big(\hat p_1^{\mathrm{pre}} - \hat p_0^{\mathrm{pre}}\big) .$$

The pre-period excess is a placebo: it exposes residual selection that the covariate match leaves behind, and the difference removes any time-invariant commune-level propensity. The teeth of the endogeneity are then displayed directly by a control-definition grid, in which swapping the primary control for the near-empty never-ever-certified set is shown to recover a composition gap rather than a disaster effect. Identification is calendar-anchored rather than event-time: the cohort is compared over fixed common windows, which removes the calendar confound and yields the placebo, at the cost of not exploiting within-year event timing.

Confound two is the address artefact, and it is elevated from a nuisance to the paper's first-class result. The identical estimand is computed a second time on the legal-seat commune (the siege join) rather than the physical establishment commune, on the same firms, with the same matching ladder and the same inference. The wedge is

$$ \omega = \Delta^{\mathrm{etab}} - \Delta^{\mathrm{siege}} ,$$

reported for each cohort alongside both underlying estimates and benchmarked against the cohort's own minimum detectable effect as $|\omega| / \mathrm{MDE}$. The mechanism by which the wedge arises is misassignment, whose share among exposed establishments is

$$ m = \frac{1}{|E|}\sum_{j \in E} \mathbf{1}\big\{ \mathrm{com}^{\mathrm{siege}}(j) \neq \mathrm{com}^{\mathrm{etab}}(j) \big\} ,$$

reported together with the share whose siege falls inside the control set, which is the part of the misassignment that actively moves an establishment across the treatment boundary.

### 4.3 Inference, minimum detectable effect and verification

Intervals on rates are Wilson 95 per cent intervals. Intervals on the excess, the wedge components and the difference-in-differences come from a seeded commune-cluster bootstrap of 400 draws, which resamples whole communes so that within-commune correlation of outcomes is respected. Every null is accompanied by a minimum detectable excess at 80 per cent power and 5 per cent two-sided size on the exposed arm,

$$ \mathrm{MDE} = \big(z_{0.975} + z_{0.80}\big)\sqrt{\frac{\hat p_1(1-\hat p_1)}{|E|} + \widehat{\mathrm{Var}}\big(\hat p_0\big)} ,$$

so that a null is reported as a bound rather than an absence. This is also the yardstick against which the address wedge is read: a distortion is material when it is comparable to the smallest effect the design could have detected.

The pipeline is deterministic with SEED = 0; the only stochastic element is the bootstrap. A second end-to-end run reproduced the three results files byte-identically, and an independent pure-pandas re-derivation reproduces every load-bearing number (headline, siege, raw, placebo, difference-in-differences, drought and misplacement) to five decimals, with all ten verification checks passing.

## 5 Results

### 5.1 The pre-specified statistic and its attack outcome: overturned

The two-year insolvency-opening rate among exposed flood-2023 establishments is 8.61 per 1,000 (Wilson 8.32 to 8.91), on 3,160 openings across 367,048 establishments. The sector, age and commune-size matched control rate is 8.65 per 1,000, standardised over 310 cells against 6,406,298 matched control establishments carrying 54,010 openings. Table 3 gives the ladder.

Table 3. The matching ladder, flood-2023 clean cohort (845 communes), etablissement join, two-year post window 2023 to 2024, against the primary control (22,910 communes with no CatNat act of any peril 2021 to 2025). Excess and rate ratio are exposed relative to the direct-standardised control. The S3 interval is the commune-cluster bootstrap over 400 draws.

| specification | cells | excess per 1,000 | rate ratio | 95 per cent CI (excess) |
|---|---:|---:|---:|---|
| S0 raw (no matching) | 1 | +0.179 | 1.021 | not computed |
| S1 match commune size | 4 | -0.189 | 0.978 | not computed |
| S2 match sector and size | 80 | -0.075 | 0.991 | not computed |
| S3 match sector, age and size | 310 | -0.040 | 0.995 | -0.70 to +0.58 |

The named excess after full matching is -0.04 per 1,000 (rate ratio 0.995, 95 per cent confidence interval on the rate ratio 0.918 to 1.066, standard error on the excess 0.34), against a minimum detectable excess of 0.43 per 1,000. The design can exclude an excess of half a case per thousand and finds essentially zero.

The attack outcome is OVERTURNED. The small positive raw excess of +0.18 per 1,000 is removed entirely by the compositional match, and its removal is confirmed by the pre-period placebo: the identical matched excess in 2021 to 2022, before the 2023 events, is +0.09 per 1,000 (-0.48 to +0.54) on a pre-period exposed rate of 5.30 per 1,000 against a matched 5.21, a clean pre-trend with no sign of pre-existing divergence. The difference-in-differences, which is the load-bearing half of the endogeneity attack, is -0.13 per 1,000 (-0.62 to +0.32, standard error 0.24). No defensible cut turns the flood insolvency response significantly positive.

Per the standing least-favourable-cut rule, the paper carries the null. The largest defensible positive point estimate is +0.48 per 1,000 (-0.11 to +0.98), the all-communes cut that admits the 35 per cent of flood-2023 communes contaminated by a later act, and it still spans zero. We state plainly that -0.04 and +0.48 are not statistically distinguishable from each other, nor either from zero; the cut that produces the larger number buys its precision (minimum detectable effect 0.25 rather than 0.43) by admitting communes whose post window contains further certifications.

### 5.2 What the null does and does not mean at this altitude

The estimand is failure after certified events on the compensated-event population. Read at that altitude, the result is that certified flood exposure in 2023 is followed by no detectable excess registered-entity insolvency over the two following years, with a bound of about half a case per thousand establishments. It is not an estimate of the effect of flooding, because certification is requested and granted on damage, and the refusal margin that would break that selection is not in the open register.

The broader closure margin agrees. Using SIRENE administrative closure of any kind in the post window (voluntary plus forced, and far commoner than insolvency), the exposed two-year closure rate is 146.6 per 1,000 against a matched control of 149.1, an excess of -2.46 per 1,000 (-7.17 to +1.87) against a minimum detectable effect of 1.65. Certified flood exposure is associated with no excess establishment closure, and if anything a shade less.

### 5.3 The robustness grid, and the cut that is arithmetically worst and substantively indefensible

Table 4 reports the S3-matched etablissement excess across cohorts, horizons and control definitions.

Table 4. Robustness grid. Excess is the S3-matched etablissement excess per 1,000 with the commune-cluster bootstrap interval; MDE is the minimum detectable excess; exposed n and openings are counts.

| cut | excess per 1,000 | 95 per cent CI | MDE | exposed n | openings |
|---|---:|---|---:|---:|---:|
| flood-2023 clean, primary control, 2 years | -0.040 | -0.70 to +0.58 | 0.43 | 367,048 | 3,160 |
| flood-2023 all communes, primary control, 2 years | +0.481 | -0.11 to +0.98 | 0.25 | 1,158,660 | 11,205 |
| flood-2023 clean, never-ever-certified control, 2 years | +3.017 | +1.15 to +4.86 | 0.35 | 367,048 | 3,160 |
| flood-2023 clean, primary control, 1 year | -0.011 | -0.38 to +0.29 | 0.30 | 367,048 | 1,501 |
| flood-2023 clean, primary control, 3 years | -0.229 | -1.22 to +0.60 | 0.52 | 367,048 | 4,571 |
| flood-2022 clean, primary control, 2 years | +0.182 | -0.81 to +1.09 | 0.43 | 419,484 | 4,197 |
| drought-2022 clean, primary control, 2 years | +0.439 | +0.08 to +0.87 | 0.18 | 2,216,798 | 20,519 |

The horizon cuts confirm the null is not a windowing artefact: the one-year excess is -0.01 and the three-year excess -0.23, both spanning zero, and both statistically indistinguishable from the two-year headline.

One cut turns strongly and significantly positive: the never-ever-certified control (+3.017 per 1,000, interval excluding zero, rate ratio 1.539). It is reported because a referee will run it, and it is explicitly not the paper's number, for a measured reason. Only 501 of France's communes have had no CatNat act of any peril across the whole 1982 to 2026 register, ever-certification being near-universal after forty-four years, and those 501 communes hold 2.53 million establishments dominated by dense metropolitan cores. The twelve largest are the Paris arrondissements 75108 to 75120; 56 per cent of never-ever establishments sit in that top twelve, and departments 75 (Paris), 13 (Marseille) and 69 (Lyon) supply the mass. Comparing periurban flood-certified communes with metropolitan business districts recovers an urban-rural composition gap that sector, age and size matching cannot close, not a disaster effect. The +3.017 is therefore a demonstration of the certification-endogeneity attack, not a survivor of it. It is also the reason the paper cannot rise above measurement altitude, and the reason the primary control is used throughout.

### 5.4 The address artefact: the same estimand, the other address, a different answer

The identical estimand computed on the legal-seat commune rather than the physical establishment commune moves the answer materially. Among exposed flood-2023 establishments, 12.40 per cent have a siege in a different commune, 0.00 per cent have no siege row (the panel's siege attach being complete on this cohort), and 5.23 per cent have their siege inside the control set, which is the fraction that a seat join actively moves across the treatment boundary. At census scale the misassignment is of the same order: across establishments in communes with a 2016 to 2023 flood act, 22.79 per cent of all rows and 7.62 per cent of active rows belong to a legal unit whose siege is in a different commune. A seat-address join misassigns roughly one active establishment in thirteen nationally, and one exposed establishment in eight in the cohort actually estimated on.

Table 5 gives the consequence.

Table 5. The address-join wedge. S3-matched excess per 1,000, clean cohorts, two-year post window, primary control. The etablissement join uses the physical establishment commune; the siege join uses the legal-seat commune of the parent legal unit; the wedge is their difference; the last column benchmarks the wedge against the cohort's own minimum detectable effect on the etablissement arm.

| cohort | etab excess (95 per cent CI) | siege excess (95 per cent CI) | wedge (etab minus siege) | wedge / MDE |
|---|---|---|---:|---:|
| flood-2023 | -0.040 (-0.70 to +0.58) | -0.361 (-1.15 to +0.40) | +0.321 | 0.75 |
| flood-2022 | +0.182 (-0.81 to +1.09) | -0.160 (-1.25 to +0.86) | +0.342 | 0.86 |
| drought-2022 | +0.439 (+0.08 to +0.87) | +0.761 (-0.28 to +2.34) | -0.322 | 1.85 |

Three things follow, and we separate what is measured from what is inferred.

The size. The wedge is at least 0.32 per 1,000 in absolute magnitude in every cohort, and it is remarkably stable at +0.321 and +0.342 for the two flood cohorts and -0.322 for drought. Benchmarked against the design's own resolution it is 0.75, 0.86 and 1.85 times each cohort's minimum detectable effect. That is the calibration statement: on this estimand the address-join choice is of the order of the smallest effect the census can detect, and for the best-powered cohort it is nearly twice that. It is not a term that can be signed away as second-order.

The direction. The distortion is not a monotone attenuation. For flood-2023 a null of -0.04 becomes -0.36 on the seat join, about eight times the magnitude, and reads as a protective effect of certified flooding. For flood-2022 the sign flips outright, from +0.18 on the physical join to -0.16 on the seat join. For drought-2022 the seat join moves in the other direction, inflating a significant positive by 73 per cent (+0.439 to +0.761) and widening its interval from +0.08 to +0.87 out to -0.28 to +2.34, which crosses zero. So the seat join can null a positive, invert a sign, or inflate a positive out of significance, depending on the cohort. Non-monotone, direction-dependent distortion is a stronger and more awkward property than uniform understatement, because it cannot be corrected by a single sign or scaling assumption.

The honest qualification. The two joins' confidence intervals overlap heavily in every cohort, and we did not compute a paired interval on the wedge itself. The wedge is therefore a displacement of the point estimate, benchmarked against the design's resolution, and not a statistically significant difference between two estimators. What the design does establish precisely is that a researcher choosing between two address concepts available in the same register, with the same firms, the same matching and the same windows, will report numbers that differ by three quarters to nearly two minimum detectable effects, and in one cohort with opposite signs.

The seat-join ladder shows the artefact is not created by the matching. The raw seat-join excess for flood-2023 is -0.257 against a raw etablissement excess of +0.179, so the two joins already disagree in sign before any covariate adjustment, and the gap persists at every rung (S1 -0.498 against -0.189, S2 -0.380 against -0.075, S3 -0.361 against -0.040). The seat join also loses 8,710 exposed establishments relative to the physical join (358,338 against 367,048) and 192 openings (2,968 against 3,160), which is the reclassification made visible.

### 5.5 Drought subsidence: a positive that weakens to marginal

Drought subsidence is the fastest-growing compensated peril, the one the fiscal debate turns on [5], and the only cut with a significant cross-sectional excess: +0.439 per 1,000 (+0.08 to +0.87) on 2,216,798 establishments and 20,519 openings, with a minimum detectable effect of 0.18. Put through the same placebo as the flood headline it weakens. Table 6 gives the three cohorts side by side.

Table 6. Placebo and difference-in-differences by cohort. Pre window 2021 to 2022, post window aligned to the cohort year, S3-matched etablissement excess per 1,000, commune-cluster bootstrap intervals.

| cohort | pre-period excess (95 per cent CI) | post-period excess (95 per cent CI) | difference-in-differences (95 per cent CI) | standard error |
|---|---|---|---|---:|
| flood-2023 | +0.088 (-0.48 to +0.54) | -0.040 (-0.70 to +0.58) | -0.128 (-0.62 to +0.32) | 0.237 |
| flood-2022 | +0.470 (-0.21 to +1.05) | +0.182 (-0.81 to +1.09) | -0.288 (-0.92 to +0.32) | 0.338 |
| drought-2022 | +0.175 (-0.05 to +0.42) | +0.439 (+0.08 to +0.87) | +0.265 (-0.02 to +0.57) | 0.156 |

The drought pre-period excess is already +0.175, which is residual selection the covariate match leaves behind, and the difference-in-differences is +0.265 with an interval of -0.02 to +0.57 that grazes zero. The subsidence signal is suggestive and substantively plausible, given slow-onset damage and a compensation process for clay shrinkage that is contested and slow, but it does not clear the baseline-propensity attack, and we carry it as marginal rather than established. The flood-2022 cross-sectional +0.182 is revealed as pure selection: its pre-period excess is +0.470, larger than its post-period excess, and its difference-in-differences is -0.288.

### 5.6 Where the insolvencies are, and why the sector match is load-bearing

Among exposed flood-2023 establishments the two-year opening rate is concentrated exactly where firm fragility lives, not where flooding is worst. Table 7 gives the named NAF sections.

Table 7. Two-year opening rate per 1,000 among exposed flood-2023 establishments, by NAF activity section, with Wilson 95 per cent intervals.

| NAF section | establishments | openings | rate per 1,000 | 95 per cent CI |
|---|---:|---:|---:|---|
| I accommodation and food | 16,552 | 478 | 28.88 | 26.43 to 31.54 |
| F construction | 23,355 | 562 | 24.06 | 22.17 to 26.11 |
| C manufacturing | 10,957 | 244 | 22.27 | 19.67 to 25.20 |
| G retail, wholesale and repair | 40,092 | 713 | 17.78 | 16.54 to 19.12 |
| H transport | 10,809 | 121 | 11.19 | 9.38 to 13.36 |
| M professional and scientific | 23,882 | 264 | 11.05 | 9.80 to 12.46 |
| N administrative and support | 16,269 | 139 | 8.54 | 7.24 to 10.08 |
| S other services | 29,380 | 166 | 5.65 | 4.86 to 6.57 |
| P education | 14,019 | 56 | 3.99 | 3.08 to 5.18 |
| A agriculture | 20,918 | 72 | 3.44 | 2.73 to 4.33 |
| R arts and recreation | 19,167 | 38 | 1.98 | 1.44 to 2.72 |
| L real estate | 98,644 | 114 | 1.16 | 0.96 to 1.39 |

The spread is a factor of twenty-five between accommodation and food and real estate, the latter reflecting the large tail of property-holding companies (societes civiles immobilieres) that almost never enter collective procedures. This composition is why the cell match on sector is load-bearing: without it, differences in sector mix between certified and uncertified communes masquerade as a disaster effect, which is precisely what the raw +0.179 was.

### 5.7 The administrative-lag artefact, and reproduction

The certification clock for the 773 flood-2023 acts lags the event start by a median of 33 days (75th percentile 55, 95th percentile 188); 7.50 per cent of acts lag more than 180 days and 0.91 per cent more than a year. At the two-year cohort-window horizon used here the choice between anchoring on the event date and on the certification date is immaterial. The measurement-service result is the bound this puts on shorter designs: a six-month event study anchored on the event date would misattribute the 7.50 per cent of certifications whose legal act had not yet issued, so the timing artefact is first-order only below roughly a one-year horizon.

SEED = 0 throughout. The three results files reproduced byte-identically on a second end-to-end run, and an independent pandas code path reproduces the headline, siege, raw, placebo, difference-in-differences, drought and misplacement numbers to five decimals, with all ten checks passing. Every number in this paper is computed by the pipeline on the frozen panel; none is estimated, assumed or carried over from an earlier stage without recomputation.

## 6 Discussion

### 6.1 Reading the null without over-reading it

The pre-specified substantive statistic was overturned to a precise null, and the temptation to read that null as a finding about the French compensation regime should be resisted at least halfway. The natural reading, and the one the closure margin supports, is that universal legal compensation does at the two-year firm-survival horizon what it was designed to do: the certification that triggers indemnification is followed by no wave of insolvencies, and by marginally fewer administrative closures. That reading is consistent with the modelled conclusion of the Banque de France work, which finds that current French insurance schemes reduce flood vulnerability for firms and limit its amplification through the banking system [6].

Two things stop it being a finding about insurance. First, we observe certification, not indemnification: no payout, claim or settlement variable enters this design, so the compensation channel is an interpretation laid over a null, not a measured mechanism. Second, the closest published test of that very mechanism cuts against it. Business-interruption insurance after the 2011 Christchurch earthquake produced only weak and largely statistically insignificant evidence of a survival benefit [16], which is a reason to hold the compensation reading loosely rather than to promote it. The defensible statement is narrower and still useful for financial stability work: in the compensated-event population, at a two-year horizon, on the establishment census, certified flood is not followed by measurable excess registered-entity insolvency, with a bound of about half a case per thousand.

That statement still has a direct message for the climate-and-credit agenda. Loss-propagation models that map flood exposure into probability of default and loss given default [6] encode the presumption that physical exposure translates into realised distress. In this regime, at this horizon, that translation is not visible in the insolvency record. A supervisor using such models to price physical risk into capital should treat the compensation regime as a first-order moderator and should not read an exposure ranking as an outcome ranking without testing the link against realised events, which a certification register makes possible.

### 6.2 Reconciling the null with the nearest substantive neighbour

Our null sits against a French study reporting a 2 per cent survival decline and an 8 per cent sales decline persisting five years after commune-level flood events over 2004 to 2024 [7]. We do not treat the two as contradictory without accounting for four differences, three of which that study's own mechanism findings predict would push our estimate toward zero.

Intensity dilution. That study reports its effects as driven by intense floods lasting at least one week, and larger inside the one-in-one-hundred-year floodplain. Our treatment is binary certification: all 773 flood-2023 acts are pooled, from short local mudflow episodes to prolonged inundations. If the response is concentrated in the intense tail, a pooled binary certification indicator estimates a diluted average and a null is the expected outcome rather than a contradiction. This is a testable proposition on data already downloaded, because GASPAR carries both date_debut and date_fin for every act, so an event-duration split (for example, acts with an event duration of seven days or more against the rest) is computable within the frozen panel. That cut has not been run and is listed in Section 6.5 as a binding pre-submission item. Until it is, the null is a null of a possibly diluted treatment and we do not claim otherwise.

Control contamination. The same study finds that floods in neighbouring communes depress firm performance, with magnitudes attenuating in distance. Our primary control is defined as communes with no CatNat act of any peril over 2021 to 2025, which excludes directly certified units but does not exclude the neighbours of certified units. The control set is therefore partly treated under a spillover model, and the estimated excess is biased toward zero by construction. A contiguity-excluded or distance-ring control is the obvious cut and is also listed in Section 6.5. We note that this bias runs in the same direction as the dilution bias, so the two do not cancel.

Horizon. Our insolvency window is two years because BODACC portal depth begins in 2008 and the panel runs 2021 to 2025; the neighbouring study's effects run to five years. Extending the post window to three years moves our estimate to -0.229 (-1.22 to +0.60), still spanning zero, but three years is not five, and the design cannot presently reach five. This is a scope limit, not a strength.

Population and outcome. The neighbouring study works on firms with financial information, which in France means balance-sheet filers; our universe is the establishment census including micro-firms and non-filing entities, and 21.7 per cent of establishment rows carry an activity section outside the standard NAF revision 2 mapping. Our outcome is a court event, an opening judgment recorded in BODACC, not a survival indicator constructed from panel presence and not sales. Different populations and different outcomes can both be correct. The honest summary is that the two designs measure adjacent objects and that the differences in intensity resolution, control definition, horizon and population are sufficient to accommodate both results without either being wrong.

### 6.3 The measurement finding and its reach

The paper's durable contribution is that the address-join choice, measured inside one register on one estimand with everything else held fixed, is of the order of the smallest effect the design can detect, and that its distortion is direction-dependent rather than uniform.

The reach is not French. Most firm registers carry the registered office only. The United Kingdom's Companies House does; so, in effect, do the many commercial firm databases whose geocoding resolves to a headquarters record. Any firm-level physical-risk study built on such a register attributes hazard exposure to the legal seat by construction. Where seats and physical establishments diverge, which here is 12.40 per cent of exposed establishments in the estimating cohort and 7.62 per cent of active establishments in flood-certified communes nationally, the resulting estimate can be displaced by the full size of the effect being sought. The concrete statement, and the one sentence a policy reader should take away, is that on this estimand a seat-only register would have reported certified flooding as protective, at -0.36 per 1,000, where the physical join finds -0.04.

This differs from the established asset-level results in a way that matters for how the correction is done. The published asset-level work finds monotone understatement: losses understated by up to 70 per cent, portfolio value at risk understated by a factor of three to five and a half when headquarters proxies are used [10], and aggregate flood losses higher at establishment level than at headquarter level [6]. Monotone understatement can, in principle, be handled with a scaling factor or a conservative bound. What we find cannot: the seat join moves the estimate up in one cohort and down in another, inverts a sign in a third, and in the best-powered cohort pushes a significant result out of significance. There is no single-signed correction. The only reliable remedy is the physical address where a register carries it, and where it does not, an explicit bound on the seat-versus-physical wedge before any gradient is quoted. This is also the direct within-register confirmation of a mechanism the programme's earlier work could only infer across two datasets [12], and it goes beyond that work in showing sign inversion rather than magnitude bias alone.

We are equally clear about what the wedge result is not. It is not a demonstration that the two estimators differ significantly; their intervals overlap. It is not a bias estimate for any other outcome, jurisdiction or peril. And it is measured on a matched cross-sectional excess, so it does not automatically transfer to regression coefficients or to hazard ratios estimated on the same registers, although the mechanism (a fixed share of firms placed in the wrong treatment cell) is common to all of them.

### 6.4 What the design cannot claim

Five limits bind and are stated rather than buried. First, altitude: every number is failure after certified events on the compensated-event population, never the causal effect of disasters, because certification is selected on damage and the refusal margin that would break the selection is not in the open register. Second, coarseness: commune-level treatment on establishment-level outcomes cannot resolve within-commune exposure, and near-universal ever-certification (88.08 per cent of establishments) forbids any treated-versus-never framing, as the never-ever control cut demonstrates. Third, depth: the insolvency margin runs on 2021 to 2025 because BODACC portal depth begins in 2008, so the register's forty-four-year span supports the certification descriptives and the closure margin but not a multi-decade insolvency census. Fourth, the estimand is registered-entity insolvency: 6.87 per cent of initial notices carry no parsable SIREN and are disproportionately natural persons, and the legal-unit outcome is attributed to each of the firm's establishments, so the rate is establishment-weighted firm failure. Fifth, address history: the closed-establishment misplacement figures use the current seat location rather than the seat at closure, and the historic stock files are the fix; the closure margin uses current-vintage closure dates, populated on 98.8 per cent of establishment rows, which are adequate for a 2021 to 2025 horizon but not for pre-2017 closure dating across the SIRENE 3 break.

### 6.5 Pre-submission items, stated as obligations

Four items are open and are recorded here rather than in a private note.

The event-duration split described in Section 6.2 is computable from GASPAR fields already downloaded and should be run before submission; without it the null is contestable as a null of a diluted treatment. The contiguity-excluded or distance-ring control described in the same section is likewise computable within the frozen panel and addresses the spillover-contamination critique directly. The full text of reference [7] must be obtained (the publisher pages and PDF returned HTTP 403 during the search), in order to establish whether it uses GASPAR CatNat arretes specifically, which firm file it uses, and whether it addresses the seat-versus-establishment address concept; only its abstract is presently verified. And the bibliographic record of reference [16] must be verified before submission.

On destination, we record the honest judgement. With the substantive arm occupied by [7] and the establishment-versus-headquarter contrast in France already asserted in [6], the substantive result here is not strong enough to headline a financial-stability submission on its own. The paper is a measurement paper: an open three-register artefact, a within-register wedge measured on a policy-relevant estimand and benchmarked against the design's own resolution, and a confronted null. On that framing the address-artefact ladder inherited from the programme's earlier arm (Data and Policy, then Journal of Business and Economic Statistics, then Economics Letters) is the better-matched destination, and the financial-stability ladder in the front matter is retained only as the assigned target.

## 7 Conclusion

We built and release the first open three-register join of French disaster certification: 247,701 GASPAR CatNat acts, a 22,294,044-row alive-window establishment universe carrying both the legal-seat and the physical-establishment address, and 242,120 deduplicated BODACC opening judgments, frozen as panel uk41-panel-1.0.0 from 1.31 GB of open data with no account required at any source.

The pre-specified substantive statistic was overturned. Establishments physically located in communes certified for flood in 2023 entered insolvency over the two following years at 8.61 per 1,000 against a sector, age and commune-size matched 8.65: an excess of -0.04 per 1,000 (95 per cent confidence interval -0.70 to +0.58, rate ratio 0.995) against a minimum detectable excess of 0.43. The raw +0.18 is killed by the compositional match, the pre-period placebo is a clean +0.09 and the difference-in-differences is -0.13 (-0.62 to +0.32). The largest defensible positive cut, +0.48 (-0.11 to +0.98), still spans zero, and is not statistically distinguishable from the headline. The one significant peril, drought subsidence (+0.44 cross-sectional), weakens to a marginal +0.27 (-0.02 to +0.57) under the same placebo. The broader closure margin agrees (-2.46 per 1,000, -7.17 to +1.87). The result is a precise null on the compensated-event population, reconcilable with the positive five-year survival effects reported for French floods through intensity dilution, spillover-contaminated controls, horizon and population, and we specify the two cuts that would test the first two.

The finding that survives is the measurement one. Because SIRENE carries both address concepts for the same firms, the identical matched estimand can be computed twice inside one register. It moves by at least 0.32 per 1,000 in absolute size across three cohorts, which is 0.75, 0.86 and 1.85 times each cohort's own minimum detectable effect: a null becomes a spurious protective -0.36, a sign flips, and a significant drought positive inflates by 73 per cent and loses significance. The distortion is non-monotone, so no single-signed correction exists, and a register carrying only the registered seat address would here have reported certified flooding as protective. The two joins' intervals overlap, so this is a measured displacement of the point estimate against the design's own resolution and not a significant difference between estimators. That is the claim, it is stated at the altitude the data support, and every number behind it can be recomputed from open registers with recorded checksums.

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

[16] Poontirakul, P., Brown, C., Seville, E., Vargo, J., and Noy, I. (2017). Insurance as a Double-Edged Sword: Quantitative Evidence from the 2011 Christchurch Earthquake. The Geneva Papers on Risk and Insurance - Issues and Practice, 42(4), 609-632. DOI 10.1057/s41288-017-0067-y. (Published version of the 2016 Victoria University of Wellington working paper "The role of commercial insurance in post-disaster recovery: quantitative evidence from the 2011 Christchurch earthquake"; title, author order, journal, volume/issue, pages and DOI confirmed via Crossref.)

[17] Rehse, D., Riordan, R., Rottke, N., and Zietz, J. (2019). The effects of uncertainty on market liquidity: Evidence from Hurricane Sandy. Journal of Financial Economics, 134(2), 318-332. DOI 10.1016/j.jfineco.2019.04.006.

## Appendix

### A. Reproduction

The analysis runs as deterministic scripts with SEED = 0, executed in order: the gate; the BODACC 2021 to 2025 opening-event build; five supplementary SIRENE columns at census scale (1,060 HTTP range requests, 279,488,238 bytes); the frozen three-register panel uk41-panel-1.0.0; the named statistic and the address arm; the two pre-specified attacks; the supporting findings (peril heterogeneity, closure margin, administrative lag, sector composition); and an independent verification pass. Machine-readable outputs are written to the project results files, which are the single source of truth for every number reported above. A second end-to-end run reproduced the three results files byte-identically, and the independent pandas re-derivation reproduces every load-bearing number to five decimals, with all ten checks passing.

### B. Panel construction counts

The universe of 22,294,044 establishment rows is drawn from the 43,700,154-row establishment census by excluding rows with no commune code (367,493), missing creation date (3,417,249), a closure date missing (1) or after the vintage (525), and rows closed before 2021 or created after 2025 (17,620,842). Missing creation dates affect 7.84 per cent of census rows and missing current-period start dates 1.18 per cent. 78.26 per cent of rows carry an activity code under NAF revision 2, and 21.74 per cent fall in the residual section X. The siege attach is near-complete: 0.17 per cent of universe rows lack a siege commune, against 29,417,328 SIRENs with a siege commune in the census. Parent-SIREN opening dates are capped at four per establishment (the maximum observed is five; two openings beyond the fourth are dropped across the whole universe), and 328,099 universe rows carry at least one opening event. The universe spans 35,180 communes; the primary control is the 22,910 with no CatNat act of any peril over 2021 to 2025; 12,271 communes are certified for some peril over the same period.

### C. Cohort and window definitions

The flood-2023 cohort is the 1,480 communes with a flood act starting in 2023 (event starts 2023-01-08 to 2023-12-31), of which 845 are clean, meaning no other CatNat act in the two years before certification, and 35 per cent are post-contaminated by a later act. The pre window is 2021 to 2022 and the post window 2023 to 2024, common to exposed and control. The flood-2022 cohort has 749 communes (509 clean, event starts 2022-01-08 to 2022-12-31) and the drought-2022 cohort 6,903 communes (4,813 clean, event starts 2022-01-01 to 2022-12-31), defined identically with their own aligned windows. Matching cells are the cross of NAF activity section, age band and commune-size band: 310 populated cells on the headline etablissement cut and 311 on the seat cut, with complete coverage in both.

### D. Refusal observability

The refused-certification margin was re-pinned against the frozen GASPAR vintage (sha256 1a97380eae6842658c44a5ae07c569f3d06ea8086973501f210b788317ebfbe8). The eight member files scanned carry certification grants only; none has a decision, refusal or non-recognition field, and no refusals dataset was found in the open catalogue. The refusal quasi-experiment therefore stays cut as pre-specified at the gate. A Journal Officiel annex text-mining route, in which the arrete texts list non-recognised communes, is recorded as an unverified future direction and is not promised here.
