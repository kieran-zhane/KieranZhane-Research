# The registered-office artefact: how address concentration and insolvent co-registrants invert effect estimates in firm-to-premises data linkage

Target journal: Data & Policy (Cambridge University Press)
Manuscript type: Research article
Status: G5 revision, 2026-08-07, with the adversarial-protocol v2 repairs applied and the specification-envelope repair applied to Section 7.3, which now reports the band F and band A odds ratios over all 360 admissible specifications, each with the cell that attains it. Every empirical value in this manuscript reproduces from the open pipeline in `code/` and `code/v2/` (see Data and code availability); the audit trail is `RESULTS.md`, the adjudication is `attacks/V2-ADJUDICATION.md` and the envelope measurement is `attacks/ENVELOPE-CHECK.md`.

---

## Abstract

Empirical research and official statistics increasingly join firm registers to premises-level data on address; executed naively, that join can produce a large and wrong-signed effect, whose channel we measure. Joining 1,302,387 non-domestic Energy Performance Certificates for England and Wales to the 5,734,779-company Companies House register and regressing open insolvency on premises efficiency band (A most efficient) inverts the expected gradient. Restricting to registered addresses hosting at most five companies restores the expected gradient at the endpoints, from band A to band F, rather than as a monotone ordering across every band. The cause is the registered office, not necessarily the trading address: 60.5% of companies share theirs, one address hosting 75,522. The inversion comes not from these mega-agents, whose event rate is lowest, but from mid-sized addresses whose co-registrants are already in an insolvency process. A screen defined on those co-registrants alone, never on a firm's own status, moves the naive band A odds ratio from 2.518 to 0.703; an event-matched removal of 8,881 firms and 7,760 events elsewhere leaves it between 2.774 and 2.789 over twenty draws. Company law lets an appointed office-holder move a failed company's registered office to the practitioner's premises, the institutional reading of that pattern; the register is one snapshot with no address history, so the direction of migration is not measured here. The naive model's significance is an artefact of unclustered standard errors, collapsing under address clustering while the filtered model survives. We report the threshold path and a concentration-audit protocol for register-to-premises joins.

## Impact statement

Governments and researchers routinely link company registers to place-based administrative records through the postal address, because the address is often the only shared field. This paper shows that when a firm register records a legal address that need not be the trading premises, such a link can reverse the sign of a downstream estimate, not merely add noise. Using the open UK company register and the non-domestic energy certificate register, we trace the failure to registered-office concentration and, more sharply, to a small set of addresses whose other resident companies are already in an insolvency process; a screen that never looks at a firm's own status removes them, and with them the inversion. Company law explains such addresses by the migration of a failed company's registered office to its appointed office-holder, which would make the linking variable partly an outcome, though a single register snapshot cannot measure that direction. We set out a low-cost audit that any analyst can run before matching, and we identify a single register field, an occupancy-based property identifier, whose publication would remove the entire class of artefact.

Keywords: record linkage; address matching; administrative data quality; registered office; co-registrant screening; corporate insolvency; energy performance certificates

Visual abstract: `visual_abstract.png`. The same logistic regression estimated with and without the registered-office concentration filter, with premises-clustered 95% intervals. The point estimate of the efficiency-insolvency gradient inverts under the naive join, but the inversion is not distinguishable from noise once within-address clustering is respected, while the filtered model's gradient survives.

---

## 1. Introduction

Empirical social science is increasingly built on administrative registers rather than surveys [1], and official statistics are moving the same way [2]. A single operation underlies much of this work: attaching premises-level data to firm-level data through the postal address. Energy performance certificates, business-rates records, flood maps, pollution registers, and broadband-coverage data all describe places; firm registers describe legal entities; the address is often the only field the two sides share. Whenever an analyst wants firm-level answers to a place-based question, the address join is the natural, and frequently the only available, tool. The literature that prices energy efficiency into commercial rents and asset values [3,4] and into residential transaction prices [5] is property-to-property in design, but the policy questions around the energy-efficiency gap [6] increasingly demand firm-level answers, whether firms at inefficient premises fail more often, invest less, or pass energy costs through differently, and those answers require exactly the firm-to-premises join this paper examines.

This paper documents what happens when that join is executed the obvious way, and why. We join the universe of non-domestic energy performance certificates (EPCs) for England and Wales (1,302,387 certificates describing 985,276 premises) to the complete Companies House register (5,734,779 companies) on exact normalised address, and regress an indicator of open insolvency proceedings on the premises' energy-efficiency band. The naive join delivers a result that is large and monotone in the wrong direction: firms at band A (most efficient) premises appear 2.52 times more likely to be in an open insolvency process than firms at band C premises, and firms at band F premises appear protected (odds ratio 0.64). The identical specification, estimated after excluding matches at registered addresses hosting more than five companies, produces a clean gradient in the expected direction, rising from band A (odds ratio 0.47) through band F (2.03). The concentration filter is the only difference between the two models. A researcher running the first regression, and reporting the small standard errors it returns, would publish a striking finding about energy efficiency and firm distress; the finding would be an artefact of the address field.

The energy application is the demonstration; the contribution is the general failure mode. United Kingdom company law requires a registered office, an address for the service of documents; it does not require that address to be the place where the firm trades [7]. A large industry of formation agents, accountants, and registered-office providers supplies addresses at scale [8,9]. The consequences for address matching are extreme: 5,633,517 companies with a derivable address key spread over only 2,732,427 distinct addresses, with a maximum of 75,522 companies registered at a single address, 71 to 75 Shelton Street, Covent Garden. Any join of a firm register to premises data on address, in any jurisdiction whose law separates the registered office from the trading premises, inherits this structure.

The mechanism that inverts the estimate is sharper than concentration alone, and it is the paper's central finding. If contamination were simply that agent-hosted shell companies are more distress-prone, the event rate would rise monotonically with address concentration. It does not. The open-insolvency rate by the number of companies at the registered address is a non-monotone inverted U: 0.86% at singletons, rising to 4.95% in the 101-to-1,000 band, then collapsing to 0.25% at the mega-agent addresses hosting more than a thousand companies. The mega-agents that motivated earlier framings of this problem, the addresses hosting tens of thousands of companies, have the lowest event rate in the register and contribute 1.1% of the events in the naive join; 71 to 75 Shelton Street has zero exact matches to an EPC premises and enters no regression. The stratum that carries 66% of the events is dominated by addresses at which the majority of the other resident companies are themselves in an insolvency process. A screen defined only on those other residents, never on the focal firm's own status, removes the inversion: it moves the naive band A odds ratio from 2.518 to 0.703, where an event-matched removal of the same 8,881 firms and 7,760 events from unflagged addresses moves it the other way, to between 2.774 and 2.789 over twenty draws (Section 6.4). The institutional reading of such an address is the insolvency practitioner's office. When a liquidator or administrator is appointed, control of the company's statutory affairs passes to the office-holder, who may change the company's registered office to the practitioner's own premises [10,11], so those addresses accumulate a resident population of failed companies and the address is insolvent by construction of the field. That reading is taken from statute and from Companies House guidance; it is not estimated here, and neither is its direction, because the register is a single snapshot at 2026-07-01 carrying no address history and no dissolution date. The linkage error is not that the string match is wrong; it is string-correct and the address is genuinely current. If the institutional reading is right, the outcome moved the regressor, which is a stronger failure mode of address matching, and different in kind, from the selection story it replaces.

A second finding concerns inference and is a diagnostic in its own right. The regressor is a premises attribute, constant across every firm at the same address, and the paper's whole subject is that thousands of firms share one address. Treating those firms as independent observations is the error the paper is about, and the naive model commits it in its own standard errors. Estimated with cluster-robust standard errors at the address level, the naive model's significance evaporates: the band A coefficient moves from an iid p-value below $10^{-70}$ to $p = 0.092$, and no band coefficient survives. The point-estimate inversion is real, present in raw unadjusted rates, but its apparent precision was manufactured by the independence assumption the paper spends its length demolishing. The filtered model, by contrast, has about 1.5 firms per premises and is essentially unaffected by clustering. An address-clustered standard error is therefore a cheap diagnostic that flags the artefact: it collapses the contaminated model and leaves the clean one intact.

We deliberately do not present the association that survives the filter as a causal finding. Section 8 shows that the survival design a researcher would want is not identified with any data that exists today, because the register publishes no dissolved companies. Stating what the data cannot identify, and why, is part of the contribution: the same structural features that produce the artefact, a register that describes legal entities as they stand today at addresses that serve legal rather than economic functions, also bound what any researcher can estimate from this join.

### 1.1 Contribution

The paper makes four contributions, each measured rather than asserted. First, it measures registered-office concentration as a linkage hazard, reporting both the address-level and the firm-level, size-biased, exposure distributions, whose divergence (81.4% of addresses host one company, but only 39.5% of companies sit at such an address) is the quantity that governs a matched sample. Second, it isolates the channel by which the hazard inverts a downstream estimate, using a screen defined only on the companies at an address other than the focal firm: the screen moves the naive band A odds ratio from 2.518 to 0.703, where an event-matched removal of the same 8,881 firms and 7,760 events from unflagged addresses moves it to between 2.774 and 2.789 over twenty draws. Third, it shows that an address-clustered standard error is a sufficient diagnostic for the artefact and reports that the naive model's headline significance is an artefact of iid inference while the filtered model survives. Fourth, it validates a low-cost screening rule, reports the full threshold path, and packages the whole into an audit protocol (Box 1) that any register-to-premises join can run before matching. Section 2 locates each contribution against the closest existing work.

## 2. Related work and the sharpened contribution

Record linkage has a long formal literature, from the first computerised linkage of vital records [12] through the Fellegi-Sunter decision-theoretic framework [13], its operational refinements [14], and modern treatments of matching pipelines [15,16]. Economics and the social sciences have recently absorbed this toolkit at scale, mostly for linking historical census records [17], with sobering audits: widely used automated methods produce 15% to 37% false links, and those errors are systematically related to sample characteristics rather than random [18]. A parallel statistical literature studies what linkage error does to estimation: mismatches bias regression even at low rates [19], attenuate coefficients in linked files [20,21], and require explicit correction models [22]. In administrative-data research more broadly, linkage error and linkage-induced selection are recognised as first-order threats to validity [23], with documented systematic bias from incomplete linkage [24] and from false matches [25]. Address matching specifically is known to be among the hardest linkage problems because addresses are unstandardised, hierarchical, and reused [26].

Our contribution to this literature is a mechanism its existing framework anticipates only in part. The canonical model of linkage error is mismatch noise: false links pair unrelated records, which attenuates estimated relationships toward zero [19,20,21]. Under that exchangeable-error benchmark a sign reversal is impossible. The artefact documented here is different in kind. The false matches are not noise; they are correct string matches to a genuinely shared address whose economic meaning differs across firms. Informative linkage error, error correlated with the regressor and the outcome, is a recognised concept for which sensitivity analyses exist [27], and under it a sign reversal is available in principle. What is new is a specific and measured instance of it: string-correct matches whose economic meaning is wrong, produced by a size-biased subpopulation of hub addresses concentrated at one stratum of the regressor, whose measured consequence is a sign reversal rather than attenuation. Sharper still, the dominant channel here is not linkage error of either kind. The links are correct and current, and the addresses that carry the inversion are addresses whose other residents are already insolvent. Company law and Companies House guidance account for such addresses by the migration of a failed company's registered office to its appointed office-holder, so that the naive join reads the practitioner's premises' energy band as a predictor of insolvency. Reverse causality induced by the linking variable is, to our knowledge, undocumented in the record-linkage literature. What this paper measures is the channel, and Section 6.4 measures it against a placebo; the direction is read from statute and guidance rather than estimated, for the snapshot reason Section 8 sets out.

Three lines of work sit closest, and naming the distance to each locates the contribution precisely. The nearest execution of the target join is Crampton, Gilman and Mari [28], who match UK firms (Companies House records via a commercial provider) to business premises and augment them with EPC floor areas before estimating flood effects on firm outcomes, the same join shape as ours, published shortly before this draft. Their design sidesteps the artefact rather than confronting it: they match firm names against the occupier field of a licensed premises product (Ordnance Survey AddressBase, keyed on a Unique Property Reference Number), which is the occupancy-based address source Section 9.3 identifies as the highest-value fix, and they neither measure registered-office concentration nor apply an agent filter. Buying the licensed occupier field is the practical alternative to the open-data screening rule this paper validates; our diagnosis explains why that purchase matters, and what a study without it recovers. The second neighbour is official statistics: the Office for National Statistics has documented since 2018 that formation agents register thousands of companies at single addresses, distorting sub-national business demography, and mitigates it by ad hoc exclusion of known addresses [29]. That work establishes the phenomenon at the postcode and count level for demography statistics; it constructs no firm-level, size-biased exposure measure, analyses no effect on an address join, and validates no threshold. It is the official antecedent for the phenomenon, and it motivates rather than pre-empts the present contribution. The third is the informative-linkage-error literature just cited [18,25,27]: it establishes that non-random linkage error biases estimates, but contains no result in which a size-biased concentration of hub addresses, still less an outcome-driven migration of the linking variable, reverses the sign of a downstream coefficient.

On the substantive side, the association that survives the filter connects to the small literature on energy efficiency and credit outcomes. Guin, Korhonen and Moktan [30] provide the household analogue: UK mortgages secured on energy-efficient properties are less frequently in arrears, robust to borrower income and loan-to-value, though that arrears result is itself consistent with non-energy quality channels. We find the corporate-premises counterpart: firms at F-rated premises show 2.03 times the odds of an open insolvency process relative to the band C reference. We present that association strictly as a conditional association among the survivors the register still lists, for the identification reasons Section 8 makes precise. Section 7.6 reports that the association does not steepen with sectoral energy intensity, a null too underpowered to discriminate between an energy-operating-cost reading and the alternatives.

### 2.1 Roadmap

Section 3 describes the institutions: the registered office, the office-holder's power to change it, the EPC register, and the Gazette. Section 4 documents the data. Section 5 presents the matching design and the concentration measurement, including the selection it induces. Section 6 presents the corrected mechanism: the inverted-U event-rate curve, and the isolation of the channel by a screen defined on a firm's co-registrants and tested against a matched placebo. Section 7 presents the downstream inversion and the clustering diagnostic. Section 8 states what is not identified with data that exists today. Section 9 draws the implications and states the audit protocol. Section 10 concludes.

## 3. Institutional setting

### 3.1 The registered office and its migration on insolvency

Every UK company must maintain a registered office, the address to which statutory communications and notices may be addressed [7]. The law requires an address for the service of documents; it does not require, and has never required, that the company trade from it. Accountants, solicitors, and formation agents therefore lawfully supply registered-office addresses as a service, and a company's registered office is frequently its agent's office. The Economic Crime and Corporate Transparency Act 2023 tightened the rule to an appropriate address at which delivery can be acknowledged, in force from March 2024 [31]; an agent's or other third-party provider's address continues to satisfy the requirement, provided it meets the appropriate-address test, as Companies House guidance makes explicit [32]. The concentration documented in Section 5 is therefore a post-reform measurement, taken from the July 2026 register.

One feature of the registered office is central to the mechanism of Section 6 and is easily overlooked. The address can be changed at any time by notice to the registrar [10], and when a company enters an insolvency process, control of its statutory affairs passes to the appointed office-holder, a liquidator or administrator. In practice the office-holder changes the company's registered office to the practitioner's own premises, so that statutory correspondence is directed to whoever is now administering the company; Companies House operates a dedicated process for changing the registered office of a company in liquidation [11]. The consequence is that a practitioner's office accumulates the registered addresses of the failed companies on its caseload. The address is then insolvent by construction of the field, and any premises attribute measured at that address, including its energy band, becomes correlated with insolvency for a reason that has nothing to do with the premises. Section 6 identifies these addresses empirically and shows they carry the majority of events in the naive join.

Companies House publishes the register as a free monthly bulk product, the Basic Company Data snapshot [33]. Two properties of this product matter for everything that follows. First, the registered office is the only address it contains; there is no trading-address field. Second, the product is explicitly a snapshot of live companies on the register [33]: dissolved companies are absent by construction, a fact whose consequences Section 8.1 quantifies.

### 3.2 The non-domestic EPC register

Energy performance certificates are required in England and Wales when a building is constructed, sold, or let [34]. A non-domestic certificate records an asset rating, a standardised-occupancy modelled measure of the building's energy performance rather than its measured consumption, banded A+ (an asset rating of zero or below) through G (worst), together with the floor area, the address, and increasingly a Unique Property Reference Number (UPRN). The full register is published in bulk [35]. The register describes buildings and transactions, not occupants: no field identifies the occupier, the tenure, or the company registration number of any party. Known quality issues include internal recording errors [36] and measurement error in the ratings themselves [37]. The asset rating is also not strictly comparable across lodgement years, because the modelling methodology has moved under successive Building Regulations revisions; our concern in this paper is orthogonal to both, arising not from the certificates' content but from what an address means on each side of the join, but the comparability limitation bears on the interpretation of the surviving association and is noted in Section 7.6.

### 3.3 The Gazette

The Gazette is the United Kingdom's official public record; corporate insolvency events (winding-up orders, administrator appointments, and creditors' voluntary liquidation resolutions and appointments) must be notified there [38]. Notices usually, but not always, carry the company registration number, which permits linkage to the register without address matching. We use Gazette notices from 2022 to 2024 as an alternative outcome source and, more importantly, as the instrument that quantifies register attrition in Section 8.1.

### 3.4 Minimum energy efficiency standards

The Energy Efficiency (Private Rented Property) (England and Wales) Regulations 2015 prohibit letting non-domestic property rated F or G: from 1 April 2018 for new lettings, and from 1 April 2023 for all continuing lettings [39]. Residential-sector evidence shows the standard moved prices of affected properties [40]. Section 8.3 reports what the certificate register can and cannot say about the non-domestic standard.

## 4. Data

Table 1 summarises the four sources. Raw payloads are read in place from their download locations and are never copied or redistributed; download provenance, checksums, and licence terms are recorded in the repository manifest.

Table 1: Data provenance. All row counts computed by the pipeline; licences as published by each source.

| Dataset | Source and licence | Coverage used | Role |
|---|---|---|---|
| Non-domestic EPC register | MHCLG/DESNZ bulk download [35]; Crown copyright, OGL-compatible, obtained under the register's download terms | 1,302,387 certificates, England and Wales, lodged 2012-2026 | Premises attributes: band, floor area, address, UPRN |
| Companies House Basic Company Data | Free bulk product, snapshot 2026-07-01 [33]; Crown copyright, reuse permitted | 5,734,779 companies | Registered addresses, SIC codes, status, incorporation date, accounts category |
| The Gazette | Official public record [38]; OGL v3 (personal-data reuse excluded) | 55,716 corporate insolvency notices, 2022-2024 | Insolvency events; register-attrition measurement |
| ONS energy intensity | UK Environmental Accounts [41]; OGL v3 | 20 SIC sections, 2019 values (TJ per GBP million GVA) | Sectoral energy-intensity covariate |

### 4.1 EPC certificates to premises

The register contains 1,302,387 certificate rows lodged between 2012 and 2026. Field coverage is unusually strong for administrative data: the asset rating and its band are populated for 100.0000% of rows, floor area for 100.0000% (all positive), a BS7666-valid postcode for 99.9991%, and a UPRN for 90.31%. Exactly one certificate carries an implausible inspection date (year 0224, lodged 2024); it is flagged and nulled rather than repaired.

A certificate is one lodged assessment, and a premises can hold many over time, so the analytical unit must be constructed. We key each certificate to a premises identifier: the UPRN where present, otherwise the normalised postcode and address. Deduplication proceeds in two documented steps. First, duplicate certificate numbers are collapsed to the latest lodgement; this removes zero rows, itself a finding, since it establishes that the annual publication files do not overlap. Second, multiple lodgements for the same premises on the same inspection date (re-issues and clerical re-lodgements of a single assessment) are collapsed to the latest, removing 67,017 rows and leaving 1,235,370 certificates. Certificates for the same premises on different inspection dates are distinct observations by design. The premises-level snapshot (latest inspection per premises) contains 985,276 premises, keyed by UPRN for 867,996 and by address for 117,280. The band distribution is C 326,773, D 254,640, B 190,063, E 127,893, A 39,643, G 24,433, F 19,194, A+ 2,637; worse-rated premises are smaller (median floor area 372 m² at band A against 134 m² at band G). Because UPRN coverage is vintage-dependent, near-universal for recent lodgements and back-filled for older ones, address-keyed premises skew toward older certificates, a point that interacts with the comparability limitation of Section 3.2.

One structural limitation must be stated at the outset: the UPRN cannot support the firm join. Companies House publishes no UPRN, and no open UPRN-to-company crosswalk exists (AddressBase, the UPRN authority, is licensed). The UPRN therefore serves premises identity only, and the firm match must run on postcode and address text.

### 4.2 Companies House

The 2026-07-01 snapshot holds 5,734,779 companies. A usable postcode exists for 98.23%, a non-empty normalised address for 98.92%, and a derivable registered-address key for 98.23% (5,633,517 companies); a primary SIC code for 95.96%. Three address-adjacent fields are measured because Section 5 shows they matter: the structured care-of field is populated for 0.45% of companies, the string "C/O" is written into the address text of 2.78%, and a PO box is recorded for 0.58%. The register contains no dissolved companies: the dissolution-date field is populated for 0 of 5,734,779 rows, and no dissolved status code exists in the file.

### 4.3 Gazette notices

The Gazette sample holds 55,716 corporate insolvency notices: winding-up orders (8,388) and administrator appointments (4,646) spanning January 2022 to December 2024, and creditors' voluntary liquidation (CVL) resolutions (21,165) and liquidator appointments (21,517) covering 2023 only. The non-uniform window is a property of the collection run, not of the Gazette itself, and Section 8.2 traces its analytical consequences. A company registration number is extractable from 65.57% of notices overall, ranging from 99.06% for CVL liquidator appointments to 13.08% for CVL resolutions. Two internally consistent windows are used downstream: window A is 2023, all four event types; window B is 2022 to 2024, winding-up and administration only.

### 4.4 Sectoral energy intensity

Energy intensity by SIC section (terajoules per million pounds of gross value added, 2019, reallocated to final consumer) comes from the ONS Environmental Accounts [41], covering 20 sections; 97.03% of the primary analysis sample carries an intensity value.

## 5. Matching and the concentration measurement

### 5.1 Match tiers

Both address sides are normalised identically (case, punctuation, whitespace, and common abbreviation folding, versioned in the pipeline), and all matching blocks on exact normalised postcode. Two tiers are defined. Tier 1 (T1) requires the full normalised address strings to be identical, which places a company not merely in the same building as a certificate but at the same named floor and unit where one is named. Tier 2 (T2) requires the same street number plus at least one shared alphabetic token, the loosest join a careful analyst might plausibly defend. Section 5.3 rejects T2 on evidence, and every analytical result in this paper uses T1.

Figure 1 traces both sides of the funnel, from raw certificates and raw register rows to the estimation sample. The numbers at each stage appear in the subsections below.

![](figures/Figure_1_matching_funnel.png)

Figure 1. Matching funnel: EPC non-domestic premises to Companies House firms. Panel A, premises side: 1,302,387 certificates lodged 2012-2026; 1,235,370 after deduplication to premises by certificate date; 985,276 distinct premises; 985,274 with a usable postcode and address; 109,183 (11.1%) matched to at least one company on exact normalised address; 101,567 (10.3%) surviving the registered-office concentration filter. Panel B, firm side: 5,734,779 companies on the 2026-07-01 register; 5,633,517 (98.2%) with a usable address; 485,112 (8.5%) matched to an EPC premises; 150,018 (2.6%) in the primary sample (registered address hosting at most 5 companies); 150,018 in the estimation sample, with missing SIC retained as an explicit category. Percentages are of each panel's first row.

### 5.2 Registered-office concentration

Before matching, we measure the object that determines whether matching can work: the distribution of companies over registered addresses. Over the 5,633,517 companies with a derivable address key there are 2,732,427 distinct registered addresses. Table 2 summarises the distribution.

Table 2: Registered-office concentration, Companies House snapshot 2026-07-01, over 5,633,517 companies with a derivable address key.

| Statistic | Value |
|---|---:|
| Distinct registered addresses | 2,732,427 |
| Mean companies per address | 2.06 |
| Median companies per address | 1 |
| 90th / 99th / 99.9th percentile | 2 / 12 / 136 |
| Maximum at one address | 75,522 |
| Addresses hosting exactly one company | 81.36% |
| Companies at an address shared with at least one other company | 60.54% |
| Distinct postcodes | 978,346 |
| Maximum companies in one postcode | 88,424 |

The distribution is extreme-tailed, and its asymmetry deserves emphasis because it is the cognitive trap. Let $n_k$ denote the number of addresses hosting exactly $k$ companies. The address-level share of single-company addresses is high, but the probability that a randomly chosen company sits at a single-company address is the size-biased quantity, and the two diverge sharply:

$$\frac{n_1}{\sum_k n_k} = 81.36\% \qquad\text{versus}\qquad \frac{n_1}{\sum_k k\, n_k} = 39.46\%.$$

Four addresses in five look clean; three companies in five are not at such an address. An analyst who inspects addresses concludes that concentration is a fringe phenomenon; a company samples addresses in proportion to their size, so firm-level exposure, not address-level intuition, governs every matched sample. Figure 3 displays the full distribution, the share of companies above each hosting threshold, and the identity of the largest hosts, all of which are formation-agent or registered-office-service premises (Appendix Table A1); the largest, 71 to 75 Shelton Street, Covent Garden, hosts 75,522 companies. This string-level count is conservative: the same building also appears under a shorter normalised variant hosting a further 11,849 companies, and postcode-level concentration reaches 88,424 in WC2H 9JQ, against press and building-level figures that run above 85,000 companies. The count is an emblem of the register's address pathology, and the event rate by concentration in Section 6 shows that these mega-agent addresses are not the source of the artefact.

![](figures/Figure_3_regoffice_concentration.png)

Figure 3. The registered-office problem: Companies House records an agent's address, not the trading premises. (a) Complementary CDF of companies per registered address (log-log axes), over 2,732,427 distinct addresses holding 5,633,517 companies; the maximum is 75,522 companies at one address; the dashed line marks the N = 5 exclusion rule. (b) Share of all companies sitting at addresses hosting more than N companies: 60.5% share with at least one other firm, 40.9% sit at addresses hosting more than 5, 23.0% at addresses hosting more than 100. (c) The twelve largest hosting addresses, all formation-agent or registered-office-service premises. One building can appear under several normalised strings (71 to 75 Shelton Street appears twice), so these figures are conservative; postcode-level concentration reaches 88,424 companies in WC2H 9JQ.

### 5.3 Three measurement findings

Three findings from the measurement stage pre-empt the natural objections to the design, and each is a result a replication in any other register should expect.

First, the register's structured agent indicator is useless. The care-of field, the natural flag for an address that belongs to someone else, is populated for 0.45% of companies, and for exactly 1 of the 75,522 companies registered at Shelton Street. Filers instead write "C/O" into the address text itself (2.78% of companies, six times the structured field), which is still far too few to identify agent addresses. Agent status must be inferred from measured concentration; it cannot be read from any field.

Second, string-level concentration understates true concentration, so our filter and all reported figures are conservative for the measurement but anti-conservative for the filter. The same building appears under multiple normalised strings, as Shelton Street illustrates, and postcode-level concentration unions those variants. We filter on string-level concentration because it is the unit the match operates on, and we note that a hub split across several string variants each hosting at most five companies could pass the filter; postcode-and-primary-number filtering is the robustness variant that closes this gap, and Section 7.3 runs it.

Third, the looser match tier fails an internal consistency test and is rejected. T2 (same postcode, same street number, one shared token) generates 1,815,202 pairs against T1's 485,517, and the shared-token requirement removes only 0.153% of postcode-and-number candidates, so T2 is effectively a postcode-plus-number join. Where both the certificate address and the registered address name a floor, they can be checked against each other: among T2 pairs with a floor named on both sides, 81.88% name different floors (316,874 of 386,976). The certificate rates space the company does not occupy. For T1 the same figure is 0.00% (0 of 6,560), by construction. Because only 5.31% of certificate addresses and 5.35% of registered addresses name a floor at all, the 81.88% is a lower bound on building-level mismatch within T2; the test cannot see mismatches the strings do not expose. Sub-unit ambiguity persists even within exact matching's reach: across all matched pairs, 12.14% pair a sub-unit certificate, 5.52% pair a sub-unit certificate with a registered address naming no unit, and 119,015 pairs name different units on the two sides. T1 resolves all named-unit conflicts by construction; nothing resolves unnamed ones.

### 5.4 Match rates

Table 3 reports the tiers. T1 matches 109,183 premises (11.08% of the 985,274 matchable) to 485,112 companies (8.46% of the register). Adding T2 would roughly double both rates, which is precisely the temptation the floor test forecloses: the additional pairs are dominated by firms placed in buildings, and on floors, they do not occupy. As an outer bound, 85.89% of premises share a postcode with at least one company, so postcode-only joins, which some applied work resorts to, would manufacture almost universal but meaningless coverage. A matched premises hosts a mean of 10.25 companies (median 1, maximum 30,608; 54.77% host exactly one), and a matched company maps to a mean of 1.77 premises (maximum 100; 78.90% map to one).

Table 3: Match tiers. Premises rates are of 985,274 matchable premises; company rates are of the 5,734,779-company register.

| Tier | Rule | Pairs | Premises | % premises | Companies | % register |
|---|---|---:|---:|---:|---:|---:|
| T1 exact | identical normalised address | 485,517 | 109,183 | 11.08 | 485,112 | 8.46 |
| T2 number | same street number + shared token | 1,815,202 | 134,412 | 13.64 | 868,338 | 15.14 |
| T1 or T2 | union | 2,300,719 | 224,487 | 22.78 | 1,298,385 | 22.64 |
| Bound | premises whose postcode hosts any company | | 846,253 | 85.89 | | |

### 5.5 The primary analysis sample

The primary sample imposes two conditions jointly: a T1 exact-string match, and a registered address hosting at most five companies. Both are necessary. T1 alone still matches a firm to its agent's building whenever the agent's address string is written identically on both sides, which for large agent offices it systematically is. Formally, with $c(a)$ the number of companies registered at address $a$, the sample keeps matched pairs with $c(a_i) \le N$ at $N = 5$; Section 7.5 reports the grid on which that choice rests. Band A is significant at every integer $N \le 5$ and first loses significance at $N = 9$, so the threshold is not a knife edge; band F is also at its maximum over the whole fifty-one-point grid at exactly the chosen $N = 5$, so the threshold is at the same time the most favourable available cut for the headline number. Both facts belong to the reader's assessment of the rule, and Section 7.5 states them. The primary sample contains 150,018 companies at 101,567 premises (2.62% of the register; 10.31% of EPC premises). Requiring non-missing band, floor area, and age leaves 150,018 companies in the estimation sample, with all 1,332 events retained; a company matching more than one premises (the 150,149 primary pairs resolve to 150,018 companies, so 131 companies match a second premises) keeps the premises with the larger floor area, and the choice is insensitive because it moves few firms. Appendix Table A3 reports, at each threshold on companies hosted at the registered address, the pairs, companies and premises the rule keeps and their shares of the register and of EPC premises.

A change from an earlier draft is recorded here because it bears directly on the paper's own thesis. That draft required a non-missing SIC code, and so deleted 1,424 firms carrying 201 of the 1,332 primary events (an event rate of 14.1%, of which 199 were in liquidation). Companies in liquidation disproportionately carry no SIC in the snapshot, so the deletion was selection on the outcome inside a paper about selection. Missing SIC now enters every model as an explicit `SIC_MISSING` level, exactly as the pipeline already pools other rare levels, and the events are retained.

### 5.6 The matched sample is selected, and the selection is the point

Matching without the concentration filter does not merely admit some agent addresses; it selects for them. Table 4 compares the register, the full matched set, the T1 matched set, and the primary sample.

Table 4: Selection profiles. Matched (any tier) is T1 or T2; PRIMARY is T1 with the concentration filter at N = 5.

| | All register | Matched (any tier) | Matched T1 | PRIMARY |
|---|---:|---:|---:|---:|
| n | 5,734,779 | 1,298,385 | 485,112 | 150,018 |
| Median age (years) | 5.86 | 6.31 | 6.07 | 5.00 |
| Micro-entity accounts (%) | 32.43 | 29.59 | 30.60 | 33.12 |
| Dormant accounts (%) | 11.42 | 11.48 | 11.18 | 7.16 |
| Full accounts (%) | 1.51 | 2.48 | 1.78 | 1.31 |
| Active status (%) | 90.91 | 90.57 | 91.44 | 89.85 |
| Median companies at registered address | 2 | 56 | 52 | 2 |
| At address hosting more than 5 (%) | 40.20 | 70.44 | 69.08 | 0.00 |

The penultimate row records a consequential measurement: the median T1-matched firm shares its registered address with 51 other companies (a median of 52 companies at the address, including the firm), against a register-wide median of one other. The exact join, the tier a careful analyst would trust most, concentrates agent-hosted firms at the median relative to the register. The reason is mechanical: EPC premises are commercial buildings, and agent offices are commercial buildings with certificates. Exact address matching is therefore a magnet for exactly the addresses that poison the estimand, and the share of matched firms at addresses hosting more than five companies rises from 40.20% register-wide to 69.08% under T1. The filter reverses this: by construction 0.00% of the primary sample sits at such addresses. (The 40.20% here is a share of the full 5,734,779-company register; the corresponding share of the 5,633,517 keyed companies used in Appendix Table A2 is 40.92%.)

The filter in turn changes who is in the sample, and honesty about the estimand requires characterising the change rather than assuming it away. Table 5 shows the sectoral composition.

Table 5: SIC section composition (% of group). Shift is PRIMARY minus All register, percentage points.

| Section | All register | Matched T1 | PRIMARY | Shift |
|---|---:|---:|---:|---:|
| I Accommodation & food service | 5.48 | 9.11 | 20.29 | +14.81 |
| G Wholesale & retail trade | 13.70 | 13.74 | 22.50 | +8.80 |
| C Manufacturing | 4.36 | 3.92 | 5.10 | +0.74 |
| N Administrative & support | 7.29 | 6.97 | 4.70 | -2.59 |
| L Real estate | 11.43 | 13.03 | 7.71 | -3.72 |
| J Information & communication | 8.59 | 6.60 | 3.20 | -5.39 |
| F Construction | 10.45 | 8.85 | 4.99 | -5.46 |
| M Professional, scientific & technical | 11.74 | 10.04 | 5.36 | -6.38 |

The primary sample is shops, pubs, restaurants, and hotels: accommodation and food service rises from 5.48% of the register to 20.29% of the sample, wholesale and retail from 13.70% to 22.50%, while professional services fall from 11.74% to 5.36% and information and communication from 8.59% to 3.20%. The pattern has a simple reading: a firm appears in this sample when its registered office is its trading premises, which happens precisely for owner-operated businesses with customer-facing premises. Professional-services and IT firms register at their accountant's address or operate from home, and drop out. The sample is also younger (median 5.00 against 5.86 years), more micro-entity (33.12% against 32.43%), less dormant (7.16% against 11.42%), and less likely to file full accounts (1.31% against 1.51%) than the register. Every estimate in Section 7 is an estimate for this population: firms registered at their own trading premises, not UK companies at large. Tenure is not observed: the join establishes that the registered office coincides with the trading premises, not that the firm owns it, and the dominant sectors are heavily leasehold, so the population is owner-operated rather than owner-occupied and the band partly reflects a landlord's investment behaviour for leased premises. We regard the composition table as part of the estimand statement, in the spirit of treating selection as specification [42], and Figure 2 shows the band composition the sample inherits by sector.

![](figures/Figure_2_band_by_sector.png)

Figure 2. EPC asset-rating band composition by SIC section, primary matched sample (exact address match; registered address hosting at most 5 companies). Horizontal bars give the within-section percentage of matched premises in each band A to G; sections are ordered by combined D to G share (worst-rated first) and sections with fewer than 500 matched premises are omitted; n per section in the label. Companies House administrative SIC codes are shown as their own categories (Dormant 99999; Residents' property management 98000; Non-trading 74990) rather than forced into the SIC 2007 section they map to by division.

A coding trap discovered here is worth recording, because it will bite any user of these SIC codes. Companies House code 99999 means Dormant Company, and 98000 means Residents' property management; mapped naively by SIC 2007 division, they land in section U (extraterritorial organisations) and section T (household employers) respectively, silently labelling more than 38,000 dormant shells as extraterritorial bodies and roughly 59,000 flat-management companies as household employers. Genuine extraterritorial bodies (code 99000) number 248 on the register. The pipeline assigns these codes their own explicit categories, and Figure 2 displays them as such.

## 6. The mechanism: an inverted U and the addresses that carry it

The selection documented in Section 5 is necessary to the artefact but not sufficient to explain its direction. This section isolates the addresses that carry the direction. It is the paper's central result and it corrects a natural but wrong intuition, that agent-hosted addresses are simply full of distress-prone shell companies, which would raise the event rate monotonically with concentration and could not, by itself, reverse a sign.

One property of the evidence in this section should be stated before the evidence. Under address clustering the naive band A odds ratio is nowhere individually distinguishable from 1.0: it runs from 2.518 ($p = 0.092$) with no removal to 0.703 ($p = 0.357$) at the minimum of the screen introduced in Section 6.4, a movement of a factor of 3.6 in which no single fit is significant at conventional levels. The mechanism below therefore rests on the movement of point estimates against a size-matched and event-matched placebo, not on the separation of confidence intervals, and should be read that way.

### 6.1 Event rate by concentration is a non-monotone inverted U

Table 6 reports the open-insolvency rate among all 485,112 T1-matched firms, binned by the number of companies at the firm's registered address. The rate is not monotone in concentration. It rises from 0.86% at single-company addresses to a peak of 4.95% in the 101-to-1,000 band, then collapses to 0.25% at the mega-agent addresses hosting more than a thousand companies. Figure 5 displays the curve.

Table 6: Open insolvency by registered-office concentration, all 485,112 T1-matched firms. IP-signature addresses are defined in Section 6.2.

| Companies at registered address | n | Events | Event rate (%) | Share of T1 events (%) | A/B-band share (%) | Events at IP-signature addresses |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 70,952 | 608 | 0.86 | 5.5 | 19.3 | 0 |
| 2-5 | 79,066 | 724 | 0.92 | 6.6 | 20.8 | 191 |
| 6-20 | 47,870 | 638 | 1.33 | 5.8 | 26.5 | 338 |
| 21-100 | 91,108 | 1,635 | 1.79 | 14.9 | 23.9 | 1,211 |
| 101-1,000 | 146,103 | 7,225 | 4.95 | 66.0 | 21.9 | 6,383 |
| 1,001+ | 50,013 | 125 | 0.25 | 1.1 | 24.4 | 0 |

![](figures/Figure_5_event_rate_by_concentration.png)

Figure 5. The corrected mechanism: event rate by registered-office concentration is an inverted U. Share of T1-matched firms in an open insolvency process, by the number of companies registered at the firm's registered address (all 485,112 T1 firms). The rate rises from 0.86% at singletons to 4.95% in the 101-to-1,000 band, then collapses to 0.25% at addresses hosting more than a thousand companies. The mega-agent stratum (the address class the earlier framing of this problem named) has the lowest rate and contributes 1.1% of events. The 101-to-1,000 peak carries 66% of events and is dominated by addresses whose residents are in the majority already insolvent: 6,383 of that band's 7,225 events sit at such (IP-signature) addresses. Across all strata, 74.1% of unfiltered T1 events sit at IP-signature addresses. The institutional reading of those addresses, and its limits, are in Section 6.2.

### 6.2 The peak is addresses whose other residents are already insolvent

Two facts identify the stratum that carries the inversion. First, the mega-agent stratum, addresses hosting more than a thousand companies, has the lowest event rate in Table 6 (0.25%) and contributes only 1.1% of the events. Formation-agent shells are overwhelmingly young, live companies, not insolvent ones. The address that leads the register's concentration, 71 to 75 Shelton Street with 75,522 companies, has zero T1 matches to an EPC premises and enters no regression; the largest concentration present in any estimation sample is 9,055 companies, at a band D building. The population that dominates the register's concentration is the least relevant to the artefact.

Second, the stratum carrying 66% of the events, the 101-to-1,000 band, is dominated by addresses at which most of the other resident companies are themselves in an insolvency process. Screening the full register for addresses hosting at least three companies of which at least half are in an open insolvency status flags 2,767 addresses (76,339 companies), and 8,123 of the 10,955 unfiltered T1 events (74.1%) sit at them, 6,383 of them in the 101-to-1,000 stratum alone. The institutional reading of such an address, set out in Section 3.1, is the insolvency practitioner's premises, to which a failed company's registered office may be migrated on the appointment of an office-holder; the address is then insolvent by construction of the field, and the naive join reads the practitioner building's energy band as a predictor of insolvency. Two limits on that reading are stated here and not qualified again. The label is read from statute and guidance, not observed: this join carries no occupier field, so nothing in this paper certifies who occupies a flagged address. And the direction is not measured: the register is one snapshot with no address history and no dissolution date, so we observe which addresses carry the inversion but never the order in which a firm's status and its registered address changed. What is measured is the channel, in Section 6.4. (The screen used here conditions on an outcome-derived property of the address, so leave-out fits that use it remove events mechanically; it is a diagnostic decomposition, not an estimation filter, and Section 6.4 replaces it with a screen that never uses a firm's own status.)

### 6.3 The A/B tilt is too small to reverse a sign

An earlier account of this artefact attributed the inversion to agent offices being large, modern, well-rated A/B buildings full of high-insolvency shells. The measured tilt does not support it. Addresses hosting more than five companies are 23.5% A/B-banded, against 20.1% for the primary sample, a difference of about 3.4 percentage points, and the A/B share is roughly flat across the concentration strata of Table 6 (19.3%, 20.8%, 26.5%, 23.9%, 21.9%, 24.4%). A tilt of this size cannot reverse the sign of a coefficient. The inversion is not a diffuse property of well-rated agent buildings; it is a small number of addresses whose resident companies are already insolvent. We withdraw the A/B-building account.

### 6.4 The channel isolated by a screen that never uses a firm's own status

The screen of Section 6.2 flags an address by the insolvency status of its residents, which includes the focal firm, so removing flagged firms removes their events by construction. The decomposition that carries weight uses the refinement that avoids this. For firm $i$ at address $a$, count the companies at $a$ other than $i$ that are in an open insolvency status; flag $i$ when that count is at least $k$ and is at least half of the other residents, requiring at least three residents. The flag is a property of a firm's neighbours only, so it cannot remove a firm on account of its own outcome.

Sweeping $k$ over every integer to the observed maximum of 647 moves the naive band A odds ratio below 1.00 at every $k$ from 1 to 75, with a minimum of 0.703 at $k = 6$, which removes 8,881 firms and 7,760 events (Table 7). Above $k = 100$ the screen empties and band A returns to the baseline: 1.389 at $k = 100$, 2.294 at $k = 300$, and 2.518 at $k = 647$, where it removes one firm and no events. Band F loses its apparent protection over the same range, moving from 0.643 to 1.133 at $k = 6$.

The comparison that gives the movement its meaning is an event-matched placebo. At $k = 6$, removing the same number of firms and the same number of events from unflagged addresses, matched on companies-per-address decile and EPC band over twenty draws, leaves band A between 2.774 and 2.789. An event-matched removal of the same size from anywhere else moves the coefficient away from 1.0, not towards it, and the observed 0.703 is nowhere near that distribution. As Section 6 states, no individual fit in the sweep is significant under address clustering; the evidence is the contrast between the screened removal and the matched placebo, not the width of either interval. Removing all 2,767 addresses flagged by the Section 6.2 screen (M4x2) has the same qualitative effect, band A 0.761 and band F 1.164, but that screen uses the focal firm's own status and removes 74% of the events by construction.

Table 7: Decomposition of the naive model, band odds ratios versus band C. Leave-self-out rows flag a firm when at least $k$ of the other companies at its address are in an open insolvency status and are at least half of the other residents, with at least three residents; the focal firm's own status is never used. Band A p-values are address-clustered. Band G was not computed on the leave-self-out sweep.

| Model | n | Events | Band A (p) | Band F | Band G |
|---|---:|---:|---:|---:|---:|
| M4 all T1 | 485,112 | 10,955 | 2.518 (0.092) | 0.643 | 1.701 |
| M4r1 all T1 (earlier specification) | 476,437 | 10,625 | 2.621 | 0.625 | 1.564 |
| M4L leave-self-out, $k = 1$ | 475,655 | 2,955 | 0.750 (0.465) | 1.179 | |
| M4L leave-self-out, $k = 6$ (minimum) | 476,231 | 3,195 | 0.703 (0.357) | 1.133 | |
| M4L leave-self-out, $k = 100$ | 478,209 | 4,832 | 1.389 (0.472) | 0.993 | |
| M4x2 minus all 2,767 IP-signature addresses | 475,789 | 2,832 | 0.761 | 1.164 | 1.466 |

Withdrawn from an earlier draft, and recorded here rather than dropped silently: that draft isolated the inversion to the three largest band A addresses of this kind, reporting that removing 3 addresses out of 2.7 million moved band A from 2.518 to 0.522. The arithmetic is correct and reproduces. The inference is not evidence, because the three addresses were selected on the band whose coefficient they were then used to move, on a signature defined by the outcome, and on size. A candidate list assembled that way tells a reader nothing about how much of the inversion the class of addresses carries, whatever number it returns, and the decomposition is withdrawn. The leave-self-out screen above replaces it and is swept over the whole integer range of $k$ rather than written by hand.

## 7. The downstream inversion, and clustering as its diagnostic

### 7.1 Outcome and specification

The outcome is an open insolvency process recorded on the 2026-07-01 register: a company status of liquidation, administration, receivership, voluntary arrangement, or related codes. Section 8.1 explains why this, and not a hazard of failure, is the identified estimand. The specification is a logistic regression with band C (the modal band) as reference:

$$\Pr(Y_i = 1 \mid \mathbf{x}_i) \;=\; \Lambda\!\Big(\alpha \;+\; \sum_{b \ne \mathrm{C}} \beta_b\, \mathbb{1}[B_i = b] \;+\; \gamma \log A_i \;+\; \delta\, T_i \;+\; \boldsymbol{\eta}^{\prime}\mathbf{s}_i \;+\; \boldsymbol{\lambda}^{\prime}\mathbf{p}_i\Big),$$

where $\Lambda(u) = (1+e^{-u})^{-1}$, $B_i$ is the premises' asset-rating band, $A_i$ the floor area in m², $T_i$ the firm's age in years, $\mathbf{s}_i$ SIC-section indicators (with the administrative codes and the missing-SIC level as their own categories), and $\mathbf{p}_i$ postcode-area indicators (105 levels).

Three estimation decisions respond to problems the data forced, and each is reported because silently absorbing it corrupted an earlier run. First, band A+ contains 101 firms and 0 events in the primary sample: perfect separation, under which the maximum-likelihood estimate does not exist [43]. Penalised likelihood is the standard remedy [44]; we instead pool A+ into A for estimation (preserving A+ in all descriptive counts), because a band with no events cannot support a coefficient of its own and the pooled scale keeps every model comparable. By the same pre-specified rule, categorical levels with fewer than 100 observations or zero events are pooled into an explicit other category, whose dummy is dropped, so a zero-event band level merges into the reference category. Second, models are fitted by iteratively reweighted least squares with convergence asserted; the fitting routine withholds all coefficients from any model that fails to converge. Third, and most important for the inference below, the band regressor is a premises attribute constant across every firm at the address, so the default independence assumption is wrong by construction, the exact error the paper is about. Every model therefore carries cluster-robust standard errors at the premises level (and, identically here, the registered-address level); the clustered column is the inference, and the iid p-value is shown only for contrast. Event rates are low (0.888% in the primary sample, 1 in 113), within the range where the logit remains serviceable but rare-events caveats apply [45].

### 7.2 Descriptive gradient

Table 8 reports the unadjusted rates in the primary sample. The raw gradient already runs the expected way: 0.705% at band A rising to 1.609% at band F, with band G imprecise on 31 events.

Table 8: Open insolvency by band, primary sample (150,018 firms; register status at 2026-07-01).

| Band | n | Events | Rate (%) |
|---|---:|---:|---:|
| A+ | 101 | 0 | 0.000 |
| A | 2,835 | 20 | 0.705 |
| B | 27,219 | 213 | 0.783 |
| C | 55,176 | 422 | 0.765 |
| D | 40,797 | 396 | 0.971 |
| E | 19,383 | 215 | 1.109 |
| F | 2,175 | 35 | 1.609 |
| G | 2,332 | 31 | 1.329 |

### 7.3 M1: the filtered model, and why it survives clustering

Table 9 reports the primary model. The adjusted gradient is monotone from A through F in the endpoints: band A firms show roughly half the odds of an open insolvency process relative to band C (odds ratio 0.466), bands D and E rise (1.213 and 1.388), and band F reaches 2.034 (premises-clustered 95% CI 1.380 to 2.999, $p = 3.4 \times 10^{-4}$). Larger and older firms are more likely to be in an open process, consistent with larger and older firms taking longer to liquidate, the survivorship channel dissected in Section 8.1 operating inside the estimate.

Table 9: M1, open insolvency, primary sample. Logit, reference band C; controls SIC section (missing SIC an explicit level), log floor area, age, postcode area. n = 150,018; 1,332 events; 101,482 premises; pseudo-R² = 0.166. CIs and p are premises-clustered; the final column gives the iid p for contrast.

| Term | Odds ratio | 95% CI (clustered) | p (clustered) | p (iid) |
|---|---:|---|---:|---:|
| Band A | 0.466 | 0.271-0.799 | 0.0055 | 0.0014 |
| Band B | 0.906 | 0.746-1.100 | 0.319 | 0.263 |
| Band C | reference | | | |
| Band D | 1.213 | 1.030-1.429 | 0.0203 | 0.0082 |
| Band E | 1.388 | 1.140-1.689 | 0.0011 | 0.00019 |
| Band F | 2.034 | 1.380-2.999 | 0.00034 | 0.00014 |
| Band G | 1.553 | 0.983-2.454 | 0.059 | 0.029 |
| log floor area (m²) | 1.176 | 1.113-1.243 | 8.8e-9 | 3.9e-12 |
| Age (years) | 1.045 | 1.043-1.048 | 1.8e-213 | 5.0e-229 |

The interval in that band F row is one specification's interval and not a bound over specifications, and the specification space has now been enumerated from this pipeline's own code and estimated cell by cell with the same estimator. Over the 360 admissible specifications that code defines, namely the concentration cut at each realised value at or below five, either open-insolvency definition, either missing-SIC rule, the sector-intensity and band-by-intensity variants, all three certificate-vintage settings and both concentration keys, the band F odds ratio ranges from 1.273 (premises-clustered 95% CI 0.644 to 2.519, $p = 0.49$), at $N = 1$ with the open-insolvency outcome, lodgement-year fixed effects and the postcode-and-primary-number concentration key, to 2.133 (1.420 to 3.206, $p = 2.7 \times 10^{-4}$), at $N = 5$ with sector energy intensity and no vintage fixed effects; the band A odds ratio ranges from 0.165 (0.044 to 0.613, $p = 7.1 \times 10^{-3}$), at $N = 1$ with the terminal-insolvency outcome, the band-by-intensity interaction and transaction-type fixed effects, to 0.726 (0.379 to 1.389, $p = 0.33$), at $N = 4$ with sector energy intensity, transaction-type fixed effects and the postcode-and-primary-number key. Band F exceeds one and band A falls below one at every one of those 360 cells, without exception, so the direction of the endpoint gradient is robust to the whole space and not merely to the one-at-a-time variants published elsewhere in the paper. The magnitude is not: the headline 2.034 sits at the 94th percentile of the 360 values, 153 of the 360 band F intervals cover one, and five band F point estimates fall below 1.380, all five of them at $N \le 2$ with lodgement-year fixed effects. Those one-at-a-time variants are the threshold rows of Table 12, which estimates the primary specification at registered addresses hosting at most N companies, and the certificate and sample variants of Table 13. The clustering ladder is not among the dimensions crossed here, because coarsening the clusters changes the covariance and not the fit, and Table 10 reports it separately. Held at the defended cut of $N \le 5$, which is the sample the rest of the paper uses, none of the 72 band F intervals covers one and the least favourable is 1.811 (1.148 to 2.858, $p = 0.011$), at $N = 5$ with the terminal-insolvency outcome, lodgement-year fixed effects and the postcode-and-primary-number key; band A's interval, by contrast, covers one in 28 of those same 72 cells. Across those 72, band A runs from 0.358 (0.193 to 0.665, $p = 1.2 \times 10^{-3}$), at the terminal-insolvency outcome with no sector intensity, no vintage fixed effects and the registered-address concentration key, which is the cell Table 13 publishes as M1s, up to 0.714 (0.379 to 1.347, $p = 0.30$), at the open-insolvency outcome with sector intensity, transaction-type fixed effects and the postcode-and-primary-number key. The 360 is a floor on the space rather than the whole of it, because three published arms, the 2019-onward vintage restriction among them, are on-off sample switches with no enumerable level set; probed at the extreme cells they move the range further out rather than back, the 2019-onward restriction raising the band A maximum from 0.726 to 0.763.

The filtered model survives clustering, and that is itself a result. Because the filtered sample averages about 1.5 firms per premises, premises clustering barely moves its precision: band F stays at odds ratio 2.03 (clustered $p = 3.4 \times 10^{-4}$) and band A at 0.47 (clustered $p = 5.5 \times 10^{-3}$). Section 7.4 shows the contrast on the unfiltered sample, where premises clustering widens the band A interval until it covers one and every band coefficient loses conventional significance.

The premises level is the finest level available, and a referee is entitled to ask whether a coarser one would undo the result, since dependence in premises attributes plausibly runs to the street, the postcode or the local authority. Table 10 answers it over a ladder of nine levels enumerated from the parsed address fields. The band F point estimate is 2.034 at every level, because coarsening the clusters changes the covariance and not the fit, and its clustered p-value stays between $2.1 \times 10^{-4}$ and $4.5 \times 10^{-4}$ throughout, on no fewer than 105 clusters at the sparsest level.

Table 10: M1 band F under nine clustering levels. Same fit throughout, n = 150,018 and 1,332 events; only the covariance estimator changes. The iid row is the same fit with independent errors.

| Clustering level | Clusters | Mean firms per cluster | Band F OR | 95% CI | p |
|---|---:|---:|---:|---|---:|
| Premises key | 101,482 | 1.48 | 2.034 | 1.380-2.999 | 3.4e-4 |
| Registered address | 101,482 | 1.48 | 2.034 | 1.380-2.999 | 3.4e-4 |
| Normalised address string | 94,287 | 1.59 | 2.034 | 1.380-2.999 | 3.4e-4 |
| Postcode and primary number | 101,023 | 1.49 | 2.034 | 1.380-2.998 | 3.4e-4 |
| Postcode | 60,612 | 2.48 | 2.034 | 1.380-2.998 | 3.4e-4 |
| Postcode sector | 7,537 | 19.90 | 2.034 | 1.379-3.000 | 3.5e-4 |
| Postcode district | 2,231 | 67.24 | 2.034 | 1.381-2.996 | 3.3e-4 |
| Postcode area | 105 | 1,428.74 | 2.034 | 1.397-2.960 | 2.1e-4 |
| Local authority | 335 | 447.82 | 2.034 | 1.368-3.024 | 4.5e-4 |
| (iid, for contrast) | | | 2.034 | | 1.4e-4 |

The qualification the table carries should be stated with it, because it limits what the robustness proves. Band F's standard error moves only between 0.1915 and 0.2023 across the whole ladder, against 0.1867 under independence. The filtered model is insensitive to the clustering level not because the dependence has been handled well but because, once the concentration filter has removed the shared addresses, there is almost nowhere in the sample for within-cluster dependence to live. The ladder shows that the headline is not an artefact of a convenient clustering choice; it does not show that clustering is unimportant, which Section 7.4 refutes on the unfiltered sample.

A second robustness the paper's own Section 5.3 flagged and did not run is the refilter. Concentration measured on the string exposes a hub split across several normalised variants. Recomputing concentration on the whole register at postcode plus primary street number, then reselecting the primary sample at $N \le 5$, loses 6.45% of the firms (n = 140,343, 1,126 events) and leaves band F at 1.906 (address-clustered 95% CI 1.243 to 2.922, $p = 0.0031$), inside the interval reported in Table 9.

Band G is reported honestly and is not part of the ordered gradient: its odds ratio is 1.553 but its clustered interval includes one ($p = 0.059$), and its path across the exclusion threshold is erratic (Section 7.5). The ordering claim is therefore an endpoint statement, A through F, and Section 7.6 qualifies the interior.

Figure 4 displays the unadjusted rates, the adjusted odds ratios with clustered intervals, and the sensitivity path.

![](figures/Figure_4_insolvency_by_band.png)

Figure 4. Open insolvency by EPC asset-rating band (association among survivors, not a hazard; see Section 8.1). (a) Unadjusted share of primary-sample firms in an open insolvency process on the 2026-07-01 register, by band, with Wilson 95% intervals and n per band. (b) Adjusted odds ratios versus band C from M1 (logit, n = 150,018, 1,332 events; controls SIC section, log floor area, age, postcode area), with premises-clustered 95% CIs, log scale: band F 2.03 (1.38 to 3.00), band A 0.47. (c) Sensitivity to the exclusion rule: band A, band F, and band G odds ratios as the threshold N is relaxed from 1 to no filter, band G shown as a dotted line because its converged path is erratic and is reported, not omitted. The A and F gradient is stable for N of 5 or less; band A attenuates toward one and then jumps to 2.52 only when the deep-tail hub addresses enter without the filter.

### 7.4 M4: the identical model without the filter, and the iid artefact

Table 11 reports the paper's central controlled comparison: the identical specification and controls on all T1 matches, with no concentration filter. M4 estimates it on that unfiltered sample: n = 485,112, with 10,955 events, an event rate of 2.258%, roughly 2.5 times the primary sample's. The point estimates invert: band A firms appear 2.518 times more likely to be in an open insolvency process than band C, band B 1.817 times, while band F appears protective at 0.643. Under iid standard errors these are reported at overwhelming significance (band A $p = 1.5 \times 10^{-73}$; on the earlier specification, M4r1, the figure was $4.5 \times 10^{-78}$). But the band is one number per premises, and one matched premises hosts up to 30,608 companies sharing a single certificate. Premises-clustered, across 109,088 clusters, every M4 band term loses conventional significance: band A moves to $p = 0.092$, band F to $p = 0.154$, and no band coefficient is distinguishable from the null.

Table 11: M4, open insolvency, all T1 matches, no concentration filter. Identical specification and controls to M1. n = 485,112; 10,955 events (2.258%); 109,088 premises clusters. CIs and p are premises-clustered; the final column gives the iid p.

| Term | Odds ratio | 95% CI (clustered) | p (clustered) | p (iid) |
|---|---:|---|---:|---:|
| Band A | 2.518 | 0.861-7.359 | 0.092 | 1.5e-73 |
| Band B | 1.817 | 0.839-3.936 | 0.130 | 7.8e-92 |
| Band C | reference | | | |
| Band D | 1.469 | 0.846-2.550 | 0.172 | 5.6e-42 |
| Band E | 1.174 | 0.584-2.362 | 0.653 | 3.0e-05 |
| Band F | 0.643 | 0.350-1.180 | 0.154 | 0.00029 |
| Band G | 1.701 | 0.472-6.133 | 0.417 | 5.1e-08 |

Two lessons follow, and they point in the same direction. The inversion of the point estimate is real: it is present in the raw unadjusted rates of the unfiltered sample and it is produced by the channel of Section 6, not by the model, the separation handling, or the sample-size difference. But the apparent precision of the naive result is an artefact of treating tens of thousands of replicates of one building's certificate as independent observations, exactly the error the paper is about. A premises-clustered standard error, the correct default for any premises-level regressor, is therefore a cheap diagnostic that flags the artefact loudly: it collapses the contaminated model and leaves the clean one intact. Any study that joins EPC to Companies House on address without a concentration screen, and reports iid standard errors, recovers both the inversion and its spurious significance.

### 7.5 The threshold path from M1 to M4

If the channel of Section 6 is right, the naive inversion should require the hub addresses that carry it, which live in the deep tail of the concentration distribution, and should not appear as a smooth drift. Table 12 traces the band A, band F, and band G odds ratios as the threshold $N$ moves from 1 to no filter.

Table 12: Threshold sensitivity. Each row is the M1 specification estimated on T1 matches at registered addresses hosting at most N companies; band A and band G p-values are premises-clustered. The N = 4 row comes from the fifty-one-point grid of Section 7.5, which computed band A and band F only.

| N | n | Events | Band A OR (p) | Band F OR | Band G OR (p) |
|---|---:|---:|---:|---:|---:|
| 1 | 70,952 | 608 | 0.467 (0.043) | 1.645 | 1.241 (0.47) |
| 2 | 108,996 | 913 | 0.394 (0.008) | 1.566 | 1.349 (0.21) |
| 3 | 129,198 | 1,094 | 0.475 (0.015) | 1.587 | 1.784 (0.012) |
| 4 | 141,398 | 1,241 | 0.454 (0.007) | 1.875 | |
| 5 (primary) | 150,018 | 1,332 | 0.466 (0.006) | 2.034 | 1.553 (0.059) |
| 10 | 174,162 | 1,628 | 0.746 (0.383) | 1.680 | 2.013 (0.002) |
| 25 | 206,109 | 2,061 | 0.832 (0.599) | 1.340 | 1.909 (0.005) |
| 50 | 240,622 | 2,635 | 0.699 (0.294) | 1.184 | 1.636 (0.040) |
| 100 | 288,996 | 3,605 | 0.732 (0.320) | 1.103 | 3.449 (0.033) |
| No filter | 485,112 | 10,955 | 2.518 (0.092) | 0.643 | 1.701 (0.417) |

Table 12 reports selected points from a grid of fifty-one thresholds: every integer from 1 to 40, then 45, 50, 60, 70, 80, 90 and 100, then the realised concentration values nearest 150, 500 and 2,000, and the maximum, 9,055, which is the no-filter case. Four properties matter, and the first three correct an earlier over-statement. First, the gradient is stable and significant at every integer $N \le 5$: band A between 0.39 and 0.48, band F between 1.57 and 2.03, and band A holds significance at $N = 6$ ($p = 0.0014$), $N = 7$ ($p = 0.00038$) and $N = 8$ ($p = 0.032$), first losing it at $N = 9$ ($p = 0.201$), three integers past the threshold the paper defends. The primary threshold is not a knife edge. Second, as the threshold is relaxed the band A odds ratio attenuates toward one through $N \le 100$ (0.75, 0.83, 0.70, 0.73) and loses significance, then jumps to 2.52 only when the deep tail, the 101-to-1,000 hub addresses, is admitted without the filter. The inversion requires the hubs; it is not a smooth monotone drift, and describing it as one, as an earlier draft did, misstates the path. Third, band G is erratic across the threshold (1.24 to 3.45 here, and on the earlier specification 0.83 to 3.32 at $N \le 100$, $p = 6 \times 10^{-27}$) and is reported rather than concealed. Its swing is a genuine, converged feature of the data, consistent with G-rated buildings hosting agent and insolvency-related operations, not a convergence artefact; the convergence guard fixed silent non-convergence and could not, and did not, fix the G path.

Fourth, and against the paper's own interest, two features of the grid should be in front of the reader when the threshold rule is assessed. The least favourable point inside the region the paper calls stable is $N = 1$, where band A is significant only barely, at $p = 0.043$. And band F is at its maximum over all fifty-one grid points at exactly the chosen $N = 5$: 2.034 there, against 1.875 at $N = 4$, 1.971 at $N = 6$ and 1.566 at $N = 2$. Nothing in the grid is inconsistent with the rule, which holds over a wider region of $N$ than the paper originally claimed; but the defended cut is also the most favourable available cut for the headline number, and a reader is entitled to know that without having to rerun the sweep.

$N \le 5$ is therefore well-evidenced for bands A and F, but the accurate description of the path is attenuation toward one, with instability where hub addresses enter, not a smooth monotone descent.

### 7.6 Robustness and the interior of the gradient

Table 13 collects variants. Restricting the outcome to terminal insolvency processes only (M1s) leaves the gradient intact (band F 2.004, clustered $p = 6.8 \times 10^{-4}$). Excluding dormant and non-trading shells from the primary sample (M4b) changes nothing (band F 2.031), confirming that within the filtered sample the shells are already gone. Adding sectoral energy intensity without section fixed effects (M5) leaves the bands stable (band F 2.133) and estimates the intensity main effect at odds ratio 1.087 (95% CI 1.033 to 1.144, $p = 0.00125$; premises-clustered $p = 0.00125$, unchanged because the primary sample is about 1.5 firms per premises): firms in more energy-intensive sectors are more likely to be in an open process. With only 20 sections there are too few clusters to cluster the section-level intensity main effect on, so M5 is indicative only. With section fixed effects retained (M6), the intensity main effect is collinear with the fixed effects and is deliberately absorbed; an earlier specification that included both returned a zero z-statistic with an infinite confidence interval, the collinearity signature, and was removed rather than reported. All six band-by-intensity interactions in M6 are null (band F by intensity odds ratio 0.921, address-clustered $p = 0.636$ against $p = 0.621$ iid; band E 1.084, address-clustered $p = 0.303$ against $p = 0.311$ iid): the efficiency gradient shows no measured steepening with sectoral energy intensity. What that null can and cannot bear is assessed at the end of this section.

Table 13 also carries three variants that answer specific objections to the certificate rather than to the sample. Certificate vintage is the first, because asset ratings are not comparable across lodgement years (Section 3.2) and a matched F-rated premises is disproportionately one with an old certificate. Lodgement-year fixed effects over the fourteen years present leave band F at 1.927 (1.281 to 2.898, $p = 0.0016$); restricting to premises whose latest certificate was lodged in 2019 or later, which cuts the sample to n = 106,436 with 922 events, leaves it at 2.719 (1.331 to 5.556, $p = 0.0061$); transaction-type fixed effects over the five recorded types leave it at 2.035 (1.380 to 3.001, $p = 0.00034$). A joint test of band by lodgement decade returns $p = 0.765$. The direction of the gradient is not a vintage artefact, and the enumeration of Section 7.3 establishes that more strongly than these three variants can, since band F exceeds one with lodgement-year fixed effects at every concentration cut in the space; but the least favourable of those cells, band F 1.273 at $N = 1$ with the postcode-and-primary-number concentration key, is not distinguishable from no gradient at all.

Table 13: Robustness, band odds ratios versus band C. Band F p is premises-clustered. Each row is a one-at-a-time variant on the primary specification; the range over the 360 admissible combinations of these dimensions is reported in Section 7.3 and is wider than this table on both sides.

| Model | Band A | Band D | Band E | Band F | Band F p |
|---|---:|---:|---:|---:|---:|
| M1 primary (n = 150,018; 1,332 events) | 0.466 | 1.213 | 1.388 | 2.034 | 3.4e-4 |
| M1s terminal insolvency only (n = 150,018; 1,247 events) | 0.358 | 1.188 | 1.367 | 2.004 | 6.8e-4 |
| M4b excluding dormant/non-trading (n = 147,988; 1,314 events) | 0.448 | 1.194 | 1.375 | 2.031 | 3.5e-4 |
| M5 with sector energy intensity, no section FE (n = 145,567) | 0.574 | 1.224 | 1.443 | 2.133 | 2.7e-4 |
| M6 band-by-intensity interactions, section FE (n = 145,567) | 0.505 | 1.213 | 1.398 | 2.066 | 4.7e-4 |
| M1x primary minus IP-signature addresses (n = 149,774; 1,141 events) | 0.462 | 1.098 | 1.276 | 2.131 | 1.7e-4 |
| M1v1 lodgement-year fixed effects (n = 150,018) | | | | 1.927 | 0.0016 |
| M1v2 latest certificate lodged 2019 or later (n = 106,436; 922 events) | | | | 2.719 | 0.0061 |
| M1v3 transaction-type fixed effects (n = 150,018) | | | | 2.035 | 3.4e-4 |
| M1r refilter on postcode and primary number (n = 140,343; 1,126 events) | 0.547 | | | 1.906 | 0.0031 |

The M1x row qualifies the interior of the gradient, and does so because the channel of Section 6 leaks through the concentration filter as well. 244 primary-sample firms sit at IP-signature addresses, carrying 191 events (14.3% of the primary events). M1x removes them: the endpoints are robust (band A 0.462 and band F 2.131, both still significant, $p = 1.7 \times 10^{-4}$ at F), but the middle of the gradient weakens, with band D falling to 1.098 and losing significance ($p = 0.25$) and band G to 1.18 ($p = 0.48$). The A-through-F claim is therefore an endpoint statement; the interior is partly the same channel that drives the naive inversion. Because M1x conditions on an outcome-derived address property, it is a diagnostic, not the recommended estimator; the concentration screen at $N \le 5$ remains the recommendation. The leave-self-out screen of Section 6.4, which flags a firm on the insolvency status of the other residents at its address and never on its own, is the non-circular version of the same idea.

One interpretive point follows for the surviving association, which we do not read causally, and it is about power rather than about channels. The M6 interactions are null, but this design cannot detect an interaction of the size the energy-cost reading would predict. Inverting the clustered standard error of the fitted band F by intensity interaction gives a minimum detectable odds ratio of 1.633, and 1.247 at band E: a 63% steepening of the band F gradient in the most energy-intensive sectors would not reliably have been found here. We therefore report the M6 null as underpowered, in the same terms Section 7.7 uses for the Gazette outcomes, and not as evidence against an energy-operating-cost channel. The candidate readings of the band F association, energy costs, building quality, location, landlord type and premises vintage, are not separated by anything in this paper; the vintage reading alone has independent support in the non-comparability of ratings across lodgement years (Section 3.2) and the collapse of F and G letting certificates after 2018 (Section 8.3), which makes a matched F-rated firm disproportionately one at a premises with an older or non-letting certificate.

### 7.7 Gazette-event outcomes: honest nulls

Replacing the register-status outcome with Gazette notices yields nulls that are informative about power, not about the gradient. M2 (any 2023 notice, window A; 113 events in the estimation sample) and M3 (winding-up or administration, 2022 to 2024, window B; 263 events) show no significant band coefficients (M2 band A odds ratio 0.565, $p = 0.44$; band F 0.631, $p = 0.65$; M3 band A 0.490, $p = 0.17$; band F 0.509, $p = 0.35$). Floor area and age remain significant in both, confirming the models estimate something. The event counts explain the nulls: after the register attrition quantified in Section 8.1, only 113 of 150,018 primary-sample firms carry a 2023 notice (1 in 1,328), and 263 carry a 2022 to 2024 winding-up or administration notice (1 in 570). These outcomes are underpowered by construction, and a Firth-penalised refit [44] is the appropriate treatment for the quasi-separated F-band intervals they produce; we report them as underpowered rather than as evidence against the M1 association.

## 8. What this join can and cannot identify

The results above are cross-sectional associations among firms alive on the 2026 register, in a sample selected as characterised in Section 5.6, and with the regressor measured at the snapshot date, that is, after the outcome, for every firm. Three designs a reader will want are not identified with data that exists today. We state each as a finding about the data-generating institutions, with the measurement that establishes it, because these boundaries are as much a part of the artefact's anatomy as the inversion itself.

### 8.1 Survival is not identified: the register deletes its dead

The natural design is a hazard model: does premises efficiency predict subsequent firm failure? It cannot be estimated from this join, for a structural reason. The Basic snapshot contains only live companies [33]: the dissolution-date field is populated for 0 of 5,734,779 rows. The snapshot is also the only source of registered addresses, and the address is the only linkage key to a premises. The two facts compound: every company dissolved before 2026-07-01 is absent from the risk set and from the event count simultaneously, and no substitute address source can recover it. Both sides of any hazard regression are conditioned on survival to the snapshot date.

The Gazette linkage quantifies the attrition and shows it is not random. Table 14 reports link rates of 2022 to 2024 insolvency notices to the 2026 register, given an extractable company number.

Table 14: Gazette notices, 2022-2024, and linkage to the 2026-07-01 register.

| Event type | Window | Notices | Number extracted (%) | Linked | Link rate given number (%) |
|---|---|---:|---:|---:|---:|
| Winding-up order | 2022-2024 | 8,388 | 96.85 | 6,459 | 79.51 |
| Administrator appointment | 2022-2024 | 4,646 | 93.11 | 2,008 | 46.42 |
| CVL liquidator appointment | 2023 only | 21,517 | 99.06 | 6,719 | 31.52 |
| CVL resolution | 2023 only | 21,165 | 13.08 | 777 | 28.07 |
| All | 2022-2024 | 55,716 | 65.57 | 15,963 | 43.69 |

Compulsory liquidations, which take longest to close, survive on the register at 79.51%; creditors' voluntary liquidations, the modal SME insolvency route, at 31.52%. A hazard model on this risk set would estimate the hazard of slow insolvency among survivors. The bias has a knowable direction: if low-rated premises raise failure risk, firms at low-rated premises are more likely to have failed and dissolved, hence more likely to be absent, so the surviving gradient is attenuated and the M1 estimates are conservative with respect to sign. But a bounded-bias association is not a hazard, and we do not present it as one.

This is not fixable with any data that exists. Companies House publishes no historical snapshots; they cannot be bought, archived copies do not exist, and the register state of, say, 2022 was never published in bulk. Identification requires a panel of snapshots accumulated forward: a company present in month $t$ and absent in month $t+1$ has dissolved in between, and the design becomes estimable after roughly 12 to 24 months of accumulation. We began capturing the monthly Basic snapshot in July 2026 and will publish the accumulating panel; every month without capture is a month of panel no one can recover. Survivorship conditioning of exactly the kind long recognised in finance [46] is here hard-wired into the data publication regime itself.

### 8.2 The 2021-2024 energy shock: no pre-period exists

The second natural design interacts premises efficiency with sectoral energy intensity in a difference-in-differences around the 2021-2024 energy price shock. It cannot be estimated: the Gazette collection window opens in January 2022, and the shock began in late 2021. There is no pre-shock observation, hence no pre-trend and no difference to difference; the CVL series' 2023-only coverage compounds the problem by making even the within-shock window non-uniform across event types. What is computable is the cross-section: M5's intensity main effect (odds ratio 1.087) and M6's uniformly null band-by-intensity interactions, reported in Section 7.6 with their caveats. Extending the Gazette pull back to 2015 is feasible within the publisher's fair-use terms and would recover a pre-period for future work, though for the 2021 shock specifically the pre-period would remain thin.

### 8.3 MEES: a real break the register cannot attribute

The minimum energy efficiency standard prohibited new lettings of F and G rated non-domestic property from April 2018 [39]. The certificate register shows a sharp compositional break exactly there: among certificates lodged for letting transactions (570,405 certificates, 46.17% of the register), the F and G share falls from 10.41% in 2017 to 3.61% in 2018, and roughly halves again across the April 2023 all-lettings deadline (1.048% in 2022 to 0.579% in 2023; Appendix Table A4). The 2018 step is large relative to the secular decline that precedes it (24.00% in 2012 to 10.41% in 2017). The break is real, computed, and correctly timed, and the residential literature shows MEES capable of moving market outcomes [40].

It nonetheless identifies no effect on firms, and we decline to model it. First, the collapse is mechanically consistent with compliance itself: an F or G property may not be let, so F and G letting certificates stop being lodged; it is equally consistent with selective non-lodgement and with re-assessment to clear the threshold, and the register cannot separate the three (the open PRS Exemptions Register, which records lawfully exempted F and G lettings, is a partial discriminator worth future use). Second, the register records certificates, not tenancies: there is no tenancy start date and no landlord or tenant identity, and a letting can proceed on an existing valid certificate, so lodgements are a flow, not a census. Third, a firm-level design would need to know which matched firm is the landlord and which the occupier; Companies House provides neither. The break is reported as descriptive evidence that the standard bound, and nothing more.

## 9. Implications and a protocol for register-to-premises joins

### 9.1 The general failure mode

The registered-office artefact is not an energy result and not a UK curiosity. It arises whenever three conditions hold: a firm register records a legal address that need not be the economic location; a premises dataset records attributes of locations; and the join key is the address. The conditions are met by business-rates records, flood and climate-exposure maps, pollution registers, land-registry data, broadband and infrastructure coverage, and premises-level energy data, joined to any company register in any jurisdiction whose law permits registered-office services. The failure differs from classical linkage error in two ways. Exchangeable mismatch attenuates toward zero and cannot change sign [19,20]. Here the erroneous links are string-perfect matches whose economic meaning is wrong, they concentrate a distinct subpopulation at a distinct stratum of the premises distribution, and, in the dominant channel, the linking variable is plausibly moved by the outcome itself, for the institutional reason set out in Section 3.1. The induced bias is directional and sign-reversing, and in a large sample it is arbitrarily significant under iid inference. No goodness-of-fit statistic and no match-rate audit flags it, because the linkage is textually correct; only two things do, and both are cheap: measurement of the register's address-concentration structure, and an address-clustered standard error.

### 9.2 The concentration audit

The pipeline behind this paper suggests a verification protocol cheap enough to be unconditional. Box 1 states it.

Box 1: The concentration audit for register-to-premises joins.

1. Measure concentration before matching. Compute companies per address over the whole register and report both the address-level and the firm-level, size-biased, distributions. The gap between 81.36% and 39.46% is the single most informative pair of numbers in this study.
2. Distrust structured agent fields. The care-of field marks 1 of the 75,522 companies at the largest agent address; agent status must be inferred from concentration.
3. Test internal consistency before adopting a loose tier. Where both sides name a floor or unit, check agreement; the loosest defensible-looking tier here failed at 81.88%.
4. Cluster on the premises or the registered address. The regressor is a premises attribute; an address-clustered standard error collapses the contaminated model while leaving the clean one intact, and is the cheapest diagnostic available.
5. Screen on the co-registrants, never on the focal firm. Flag an address if the companies registered there other than the focal firm are in an insolvency status. On this join such addresses carry the majority of events, and removing them removes the inversion where a size-matched and event-matched removal from anywhere else does not. Compare the screened removal against that placebo rather than against a confidence interval.
6. Filter on concentration and report the whole threshold path. Report attenuation of the filtered gradient as the threshold is relaxed, with instability concentrated where hub addresses enter, rather than a single cut.
7. State the estimand the surviving sample supports. Report composition shifts against the register, as in Table 5, in the abstract and not only in a limitations section.
8. Treat estimation pathologies as reportable events. Separation [43], silent non-convergence, and section-level collinearity each corrupted an intermediate run of this study, and each is invisible if software output is transcribed uncritically.
9. Archive register snapshots now. A register that deletes its dead cannot support survival analysis retrospectively, and the panel accumulates only forward.

### 9.3 The highest-value fix

Every step above bounds error; none scores it. The single most valuable addition for this class of study is an independent, occupancy-based address source. For the UK, the Valuation Office Agency's non-domestic rating list is open, records rateable occupiers per hereditament, and would permit both a scored precision rate for the match (replacing our lower bounds) and a direct test of the assumption that the registered office equals the trading premises. A licensed occupier source achieves the same end and has already been used at scale: Crampton, Gilman and Mari [28] match firms to premises through the occupier field of Ordnance Survey AddressBase, keyed on UPRN, and thereby avoid the artefact this paper documents without needing to measure it. Licensing that field is the practical, paid alternative to the open-data screening rule validated here; the screening rule exists precisely for researchers who cannot license it. A UPRN on the company register would be better still, but no open UPRN-to-company crosswalk exists, and the UPRN authority's licensing currently forecloses that route; 90.31% of certificates already carry a UPRN with nothing on the company side to meet it. A regulator could remove this entire class of artefact with one field: an occupancy-based property identifier on the company register.

### 9.4 Reporting the traps

A paper about administrative-data traps should disclose the traps it fell into. Three from this study: the SIC placeholder codes 99999 and 98000 mislabel roughly 97,000 companies if mapped by division (Section 5.6); perfect separation in a zero-event band caused an early run to report silently non-converged coefficients, cured by asserting convergence and withholding coefficients otherwise (Section 7.1); and a section-level covariate entered alongside section fixed effects produced a zero z-statistic and an infinite confidence interval before being diagnosed (Section 7.6). A fourth is methodological and is the subject of this revision: an earlier draft mis-attributed the inversion to well-rated agent buildings and reported its significance under iid inference, and both were corrected by measuring the event-rate curve and clustering the standard errors. None of these is exotic. They are the ordinary texture of register data, and reporting them is cheaper than letting the next study rediscover them.

## 10. Conclusion

Joining a firm register to premises data on address is one of the most natural operations in modern administrative-data research, and one of the most dangerous. In the universe of English and Welsh non-domestic energy certificates and the complete UK company register, the naive join produces an efficiency-distress gradient whose point estimate is upside down, band A premises appearing to raise insolvency odds while band F protects, because the register's addresses are legal artefacts and, more sharply, because the addresses that carry the inversion are addresses whose resident companies are already insolvent. One measured filter, dropping matches at registered addresses hosting more than five companies, restores a gradient running from band A (0.47) to band F (2.03) at the endpoints; and an address-clustered standard error, the correct default for a premises-level regressor, shows that the naive model's overwhelming significance was an artefact of iid inference, collapsing the contaminated model while leaving the filtered one intact.

The channel is measured at the level the data supports. The event rate by concentration is a non-monotone inverted U, peaking not at the mega-agent addresses the register's concentration names, which have the lowest event rate and barely enter the estimate, but at mid-sized addresses at which most of the other resident companies are themselves in an insolvency process. A screen defined only on those other residents, never on the focal firm's own status, moves the naive band A odds ratio from 2.518 to 0.703, where an event-matched removal of the same 8,881 firms and 7,760 events from unflagged addresses moves it to between 2.774 and 2.789 over twenty draws; the evidence is that contrast between point estimates and a matched placebo, since no fit in the sweep is individually distinguishable from 1.0 under address clustering. Company law explains such addresses by the migration of a failed company's registered office to its appointed office-holder, which would make the linking variable partly an outcome; one snapshot with no address history cannot measure that direction, and we do not claim it as measured. The estimand that survives is honest but narrow: firms registered at their own trading premises, among whom premises efficiency and open insolvency are associated as a cross-sectional fact about survivors, an association whose direction survives every one of the 360 admissible specifications, certificate-vintage controls among them, and all nine levels of clustering, but whose magnitude does not: at the least favourable of those cells, which admits only single-occupant registered addresses and carries lodgement-year fixed effects and the postcode-and-primary-number concentration key, the band F odds ratio is 1.273 and is not distinguishable from no gradient at all. Its economic reading this design cannot fix either, its band-by-intensity null being too underpowered to exclude a 63% steepening. The designs everyone wants next, survival, the energy-shock difference-in-differences, and MEES incidence, are not identified by any data that currently exists, and we have shown exactly which institutional features, a register that deletes its dead, an event archive with no pre-period, and certificates without tenancies, would have to change, or be accumulated forward, to identify them. Until then, the concentration audit of Box 1 is the first thing any firm-premises join should be tested against, and the tests are cheap relative to the cost of publishing an inverted estimate.

## Data and code availability

All data sources are open or freely downloadable under the licences cited in Table 1; raw payloads are read in place and not redistributed, per the EPC register's download terms. The full pipeline (parsing, matching, concentration measurement, estimation, and figures) is versioned Python, rebuilds from scratch in under six minutes, and reproduces every number in this manuscript; machine-readable outputs accompany the code. A versioned public archive of the code with a citable DOI will accompany the submission.

## Declaration of competing interest

None.

## References

[1] Einav, L., and Levin, J. (2014). Economics in the age of big data. *Science*, 346(6210), 1243089. https://doi.org/10.1126/science.1243089

[2] Jarmin, R. S. (2019). Evolving measurement for an evolving economy: thoughts on 21st century US economic statistics. *Journal of Economic Perspectives*, 33(1), 165-184. https://doi.org/10.1257/jep.33.1.165

[3] Eichholtz, P., Kok, N., and Quigley, J. M. (2010). Doing well by doing good? Green office buildings. *American Economic Review*, 100(5), 2492-2509. https://doi.org/10.1257/aer.100.5.2492

[4] Fuerst, F., and McAllister, P. (2011). Green noise or green value? Measuring the effects of environmental certification on office values. *Real Estate Economics*, 39(1), 45-69. https://doi.org/10.1111/j.1540-6229.2010.00286.x

[5] Fuerst, F., McAllister, P., Nanda, A., and Wyatt, P. (2015). Does energy efficiency matter to home-buyers? An investigation of EPC ratings and transaction prices in England. *Energy Economics*, 48, 145-156. https://doi.org/10.1016/j.eneco.2014.12.012

[6] Allcott, H., and Greenstone, M. (2012). Is there an energy efficiency gap? *Journal of Economic Perspectives*, 26(1), 3-28. https://doi.org/10.1257/jep.26.1.3

[7] Companies Act 2006, c. 46, s. 86 (registered office, as substituted by the Economic Crime and Corporate Transparency Act 2023, s. 28). https://www.legislation.gov.uk/ukpga/2006/46/section/86

[8] Sharman, J. C. (2010). Shopping for anonymous shell companies: an audit study of anonymity and crime in the international financial system. *Journal of Economic Perspectives*, 24(4), 127-140. https://doi.org/10.1257/jep.24.4.127

[9] Findley, M. G., Nielson, D. L., and Sharman, J. C. (2014). *Global Shell Games: Experiments in Transnational Relations, Crime, and Terrorism*. Cambridge University Press. https://doi.org/10.1017/CBO9781107337848

[10] Companies Act 2006, c. 46, s. 87 (change of address of registered office). https://www.legislation.gov.uk/ukpga/2006/46/section/87

[11] Companies House. Change registered office of a company in liquidation, restoration or with a default address (GOV.UK guidance). https://www.gov.uk/government/publications/change-registered-office-of-a-company-in-liquidation-or-restoration

[12] Newcombe, H. B., Kennedy, J. M., Axford, S. J., and James, A. P. (1959). Automatic linkage of vital records. *Science*, 130(3381), 954-959. https://doi.org/10.1126/science.130.3381.954

[13] Fellegi, I. P., and Sunter, A. B. (1969). A theory for record linkage. *Journal of the American Statistical Association*, 64(328), 1183-1210. https://doi.org/10.1080/01621459.1969.10501049

[14] Jaro, M. A. (1989). Advances in record-linkage methodology as applied to matching the 1985 census of Tampa, Florida. *Journal of the American Statistical Association*, 84(406), 414-420. https://doi.org/10.1080/01621459.1989.10478785

[15] Christen, P. (2012). *Data Matching: Concepts and Techniques for Record Linkage, Entity Resolution, and Duplicate Detection*. Springer. https://doi.org/10.1007/978-3-642-31164-2

[16] Herzog, T. N., Scheuren, F. J., and Winkler, W. E. (2007). *Data Quality and Record Linkage Techniques*. Springer. https://doi.org/10.1007/0-387-69505-2

[17] Abramitzky, R., Boustan, L., Eriksson, K., Feigenbaum, J., and Pérez, S. (2021). Automated linking of historical data. *Journal of Economic Literature*, 59(3), 865-918. https://doi.org/10.1257/jel.20201599

[18] Bailey, M. J., Cole, C., Henderson, M., and Massey, C. (2020). How well do automated linking methods perform? Lessons from US historical data. *Journal of Economic Literature*, 58(4), 997-1044. https://doi.org/10.1257/jel.20191526

[19] Neter, J., Maynes, E. S., and Ramanathan, R. (1965). The effect of mismatching on the measurement of response errors. *Journal of the American Statistical Association*, 60(312), 1005-1027. https://doi.org/10.2307/2283401

[20] Scheuren, F., and Winkler, W. E. (1993). Regression analyses of data files that are computer matched. *Survey Methodology*, 19(1), 39-58. https://www150.statcan.gc.ca/n1/pub/12-001-x/1993001/article/14476-eng.pdf

[21] Lahiri, P., and Larsen, M. D. (2005). Regression analysis with linked data. *Journal of the American Statistical Association*, 100(469), 222-230. https://doi.org/10.1198/016214504000001277

[22] Ridder, G., and Moffitt, R. (2007). The econometrics of data combination. In *Handbook of Econometrics*, vol. 6B, ch. 75, 5469-5547. Elsevier. https://doi.org/10.1016/S1573-4412(07)06075-8

[23] Harron, K., Dibben, C., Boyd, J., Hjern, A., Azimaee, M., Barreto, M. L., and Goldstein, H. (2017). Challenges in administrative data linkage for research. *Big Data & Society*, 4(2). https://doi.org/10.1177/2053951717745678

[24] Bohensky, M. A., Jolley, D., Sundararajan, V., Evans, S., Pilcher, D. V., Scott, I., and Brand, C. A. (2010). Data linkage: a powerful research tool with potential problems. *BMC Health Services Research*, 10, 346. https://doi.org/10.1186/1472-6963-10-346

[25] Harron, K., Wade, A., Gilbert, R., Muller-Pebody, B., and Goldstein, H. (2014). Evaluating bias due to data linkage error in electronic healthcare records. *BMC Medical Research Methodology*, 14, 36. https://doi.org/10.1186/1471-2288-14-36

[26] Comber, S., and Arribas-Bel, D. (2019). Machine learning innovations in address matching: a practical comparison of word2vec and CRFs. *Transactions in GIS*, 23(2), 334-348. https://doi.org/10.1111/tgis.12522

[27] Di Consiglio, L., and Tuoto, T. (2018). When adjusting for the bias due to linkage errors: a sensitivity analysis. *Statistical Journal of the IAOS*, 34(4), 589-597. https://doi.org/10.3233/SJI-170377

[28] Crampton, B., Gilman, R.-H., and Mari, R. (2026). Staying afloat: the impact of flooding on UK firms. Bank of England Staff Working Paper, 5 June 2026. https://www.bankofengland.co.uk/working-paper/2026/staying-afloat-the-impact-of-flooding-on-uk-firms

[29] Office for National Statistics. Multiple business registrations at a single postcode, UK (methodology notes 2018 and 2019; article 2023). https://www.ons.gov.uk/businessindustryandtrade/business/activitysizeandlocation/articles/multiplebusinessregistrationsatasinglepostcodeuk/2023

[30] Guin, B., Korhonen, P., and Moktan, S. (2022). Risk differentials between green and brown assets? *Economics Letters*, 213, 110320. https://doi.org/10.1016/j.econlet.2022.110320

[31] Economic Crime and Corporate Transparency Act 2023, c. 56, s. 28 (registered office: appropriate address). https://www.legislation.gov.uk/ukpga/2023/56

[32] Companies House. Check the rules for registered office addresses and email addresses (GOV.UK guidance). https://www.gov.uk/limited-company-formation/company-address

[33] Companies House. Free Company Data Product (Basic Company Data), snapshot 2026-07-01. https://download.companieshouse.gov.uk/en_output.html

[34] The Energy Performance of Buildings (England and Wales) Regulations 2012, SI 2012/3118. https://www.legislation.gov.uk/uksi/2012/3118

[35] Ministry of Housing, Communities and Local Government / Department for Energy Security and Net Zero. Energy Performance of Buildings Register: bulk data download (non-domestic certificates, England and Wales). https://get-energy-performance-data.communities.gov.uk/

[36] Hardy, A., and Glew, D. (2019). An analysis of errors in the Energy Performance Certificate database. *Energy Policy*, 129, 1168-1178. https://doi.org/10.1016/j.enpol.2019.03.022

[37] Crawley, J., Biddulph, P., Northrop, P. J., Wingfield, J., Oreszczyn, T., and Elwell, C. (2019). Quantifying the measurement error on England and Wales EPC ratings. *Energies*, 12(18), 3523. https://doi.org/10.3390/en12183523

[38] The Gazette (London Gazette). Corporate insolvency notices, official public record. https://www.thegazette.co.uk/insolvency

[39] The Energy Efficiency (Private Rented Property) (England and Wales) Regulations 2015, SI 2015/962. https://www.legislation.gov.uk/uksi/2015/962

[40] Ferentinos, K., Gibberd, A., and Guin, B. (2023). Stranded houses? The price effect of a minimum energy efficiency standard. *Energy Economics*, 120, 106555. https://doi.org/10.1016/j.eneco.2023.106555

[41] Office for National Statistics. Energy use: by industry reallocated to final consumer and energy intensity (UK Environmental Accounts). https://www.ons.gov.uk/economy/environmentalaccounts/datasets/ukenvironmentalaccountsenergyreallocatedenergyconsumptionandenergyintensityunitedkingdom

[42] Heckman, J. J. (1979). Sample selection bias as a specification error. *Econometrica*, 47(1), 153-161. https://doi.org/10.2307/1912352

[43] Albert, A., and Anderson, J. A. (1984). On the existence of maximum likelihood estimates in logistic regression models. *Biometrika*, 71(1), 1-10. https://doi.org/10.1093/biomet/71.1.1

[44] Heinze, G., and Schemper, M. (2002). A solution to the problem of separation in logistic regression. *Statistics in Medicine*, 21(16), 2409-2419. https://doi.org/10.1002/sim.1047

[45] King, G., and Zeng, L. (2001). Logistic regression in rare events data. *Political Analysis*, 9(2), 137-163. https://doi.org/10.1093/oxfordjournals.pan.a004868

[46] Brown, S. J., Goetzmann, W., Ibbotson, R. G., and Ross, S. A. (1992). Survivorship bias in performance studies. *Review of Financial Studies*, 5(4), 553-580. https://doi.org/10.1093/rfs/5.4.553

## Appendix

### A1. The largest hosting addresses

Table A1: The six largest registered-office addresses by hosted companies, with the structured care-of field count at each. One building can appear under several normalised strings, so these are conservative.

| Companies | Postcode | Normalised address | Care-of field set |
|---:|---|---|---:|
| 75,522 | WC2H 9JQ | 71 75 SHELTON ST COVENT GARDEN | 1 |
| 42,556 | EC1V 2NX | 128 CITY RD | 5 |
| 20,672 | N1 7GU | 20 WENLOCK RD | 0 |
| 19,504 | EC2A 4NE | 3RD FLOOR 86 90 PAUL ST | 4 |
| 16,952 | EC1V 2NX | 124 CITY RD | 3 |
| 16,186 | N1 7GU | 20 22 WENLOCK RD | 10 |

### A2. Register-wide exclusion sensitivity

Table A2: Share of all companies at registered addresses hosting more than N companies, over the 5,633,517 companies with a derivable address key.

| N | Addresses hosting more than N | Companies there | % of companies | % retained if dropped |
|---:|---:|---:|---:|---:|
| 1 | 509,231 | 3,410,321 | 60.54 | 39.46 |
| 2 | 198,196 | 2,788,251 | 49.49 | 50.51 |
| 3 | 111,771 | 2,528,976 | 44.89 | 55.11 |
| 5 | 60,181 | 2,305,206 | 40.92 | 59.08 |
| 10 | 31,365 | 2,092,605 | 37.15 | 62.85 |
| 25 | 14,964 | 1,831,561 | 32.51 | 67.49 |
| 50 | 8,274 | 1,594,549 | 28.31 | 71.70 |
| 100 | 4,005 | 1,294,699 | 22.98 | 77.02 |
| 250 | 1,067 | 845,996 | 15.02 | 84.98 |
| 500 | 338 | 601,440 | 10.68 | 89.32 |
| 1000 | 110 | 448,726 | 7.97 | 92.04 |

### A3. Primary-sample construction by threshold

Table A3: T1 exact matches at registered addresses hosting at most N companies.

| Rule | Pairs | Companies | % of register | Premises | % of EPC premises |
|---|---:|---:|---:|---:|---:|
| T1 and at most 1 | 71,008 | 70,952 | 1.24 | 71,008 | 7.21 |
| T1 and at most 2 | 109,084 | 108,996 | 1.90 | 90,046 | 9.14 |
| T1 and at most 3 | 129,316 | 129,198 | 2.25 | 96,790 | 9.82 |
| T1 and at most 5 (primary) | 150,149 | 150,018 | 2.62 | 101,567 | 10.31 |
| T1 and at most 10 | 174,323 | 174,162 | 3.04 | 104,828 | 10.64 |
| T1 and at most 25 | 206,327 | 206,109 | 3.59 | 106,833 | 10.84 |
| T1 and at most 100 | 289,401 | 288,996 | 5.04 | 108,491 | 11.01 |

### A4. MEES and the composition of letting certificates

Table A4: F and G share of certificates lodged for letting transactions, selected years. The non-domestic minimum standard bound new lettings from 1 April 2018 and all continuing lettings from 1 April 2023.

| Year | Letting certificates | F/G | F/G share (%) |
|---:|---:|---:|---:|
| 2012 | 37,951 | 9,107 | 24.00 |
| 2015 | 18,773 | 3,450 | 18.38 |
| 2017 | 23,675 | 2,464 | 10.41 |
| 2018 | 34,515 | 1,246 | 3.61 |
| 2019 | 40,702 | 863 | 2.12 |
| 2021 | 45,254 | 745 | 1.65 |
| 2022 | 58,190 | 610 | 1.05 |
| 2023 | 77,233 | 447 | 0.58 |
| 2024 | 55,419 | 412 | 0.74 |
| 2026 (part) | 23,865 | 171 | 0.72 |

### A5. Reproduction

The pipeline comprises four numbered scripts: certificate parsing and premises keying; matching and concentration measurement; linkage, descriptives, and estimation; figures. A clean rebuild takes 5 minutes 51 seconds on a laptop. Address-normalisation rules are versioned and written into the intermediate files' metadata; a cache built by an older rule is rebuilt rather than silently reused. Fifty-pair hand-audit samples per match tier are exported alongside the machine-readable statistics; inspection of these samples is what surfaced the floor-disagreement diagnostic of Section 5.3. The 360-cell specification space of Section 7.3 is a separate driver under `code/v2/envelope/`: the dimensions and their levels are read off the pipeline's source by static inspection rather than supplied by hand, each cell is then fitted through the pipeline's own design and estimation functions, and the per-cell results are written to `cells.jsonl`. Its base cell reproduces the Table 9 row to every published digit. Every number in this manuscript traces to a machine-readable output committed with the code.
