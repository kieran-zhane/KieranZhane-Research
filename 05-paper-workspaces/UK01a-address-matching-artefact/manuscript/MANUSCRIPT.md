# One Address, 75,522 Companies: How the Registered Office Inverts Effect Estimates in Firm-Level Address Matching

Target journal: Energy Economics (fallbacks: Journal of Business & Economic Statistics; Data & Policy)
Manuscript type: Full-length article
Status: G3 working draft, 2026-07-16. Every empirical value in this manuscript reproduces from the open pipeline in `code/` (see Data and code availability); the audit trail is `RESULTS.md`.

---

## Abstract

Researchers increasingly join firm registers to premises-level data on address, attaching energy performance, flood exposure, business rates, or pollution to firms. We show that this join, executed naively, produces a clean, precisely estimated, and wrong-signed result, and we measure the mechanism that produces it. Joining 1.3 million non-domestic Energy Performance Certificates (EPCs) for England and Wales to the 5.7 million-company Companies House register and regressing open insolvency on premises efficiency yields an inverted gradient: firms at band A premises appear 2.6 times more likely to be in an insolvency process than band C firms ($p < 10^{-77}$), while band F appears protective (odds ratio 0.63). The identical model restricted to registered addresses hosting at most five companies restores a monotone gradient from band A (0.53) to band F (2.04). The cause is the registered office: 81.4% of addresses host exactly one company, but only 39.5% of companies sit at such an address, and a single agent address hosts 75,522 companies. Matching selects for agents: the median matched firm shares its registered address with 52 companies, against a register-wide median of two. The register's care-of field is useless as an agent flag, string-level concentration understates the problem, and postcode-and-number matching places firms on the wrong floor in 81.9% of testable pairs. The estimand the join supports is owner-occupied, premises-based small firms, not UK companies, and survival designs are unidentified because the register deletes its dead. We provide a verification checklist for any register-to-premises join.

## Highlights

- Naive address joins of firm registers to premises data yield wrong-signed effects
- Registered offices concentrate: one London address hosts 75,522 companies
- 81% of addresses host one company; only 39% of companies sit at such an address
- Address matching selects for agents: median matched firm shares its address with 52
- Dropping addresses hosting more than 5 companies restores a monotone gradient

JEL codes: C81, C55, G33, Q40
Keywords: record linkage; address matching; administrative data quality; registered office; energy performance certificates; corporate insolvency

Visual abstract: `visual_abstract.png`, the same logistic regression estimated with and without the registered-office concentration filter: the efficiency-insolvency gradient inverts.

---

## 1. Introduction

Empirical economics is increasingly built on administrative registers rather than surveys [1], and official statistics are moving the same way [2]. For energy and environmental economics, one join has become foundational: attaching premises-level data to firm-level data through the address. Energy performance certificates, business rates records, flood maps, pollution registers, and broadband coverage all describe places; firm registers describe legal entities; the address is the only field the two sides share. The literature that prices energy efficiency into commercial rents and asset values [3,4], into residential transactions [5], and into mortgage credit performance [6] rests on joins of this shape, and the policy questions surrounding the energy-efficiency gap [7] increasingly demand firm-level answers: do firms operating from inefficient premises fail more often, invest less, or pass through energy costs differently?

This paper documents what happens when that join is executed the obvious way, and why. We join the universe of non-domestic energy performance certificates for England and Wales (1,302,387 certificates describing 985,276 premises) to the complete Companies House register (5,734,779 companies) on exact normalised address, and regress an indicator of open insolvency proceedings on the premises' energy-efficiency band. The naive join delivers a result that is large, monotone in the wrong direction, and significant at $p < 10^{-77}$: firms at band A (most efficient) premises appear 2.62 times more likely to be in an open insolvency process than firms at band C premises, and firms at band F premises appear protected (odds ratio 0.63). The identical specification, estimated after excluding matches at registered addresses hosting more than five companies, produces a clean monotone gradient in the expected direction: band A odds ratio 0.53, rising through every band to 2.04 at band F. The filter is the only difference between the two models. A researcher running the first regression would publish a striking finding about energy efficiency and firm distress; the finding would be an artefact of the address field.

The mechanism is institutional, not statistical, and it is measurable. United Kingdom company law requires a registered office, an address for the service of documents; it does not require that address to be the place where the firm trades. A large industry of formation agents, accountants, and registered-office providers supplies addresses at scale [8,9]. The consequences for address matching are extreme: 5,633,517 companies with a derivable address key spread over only 2,732,427 distinct addresses, with a maximum of 75,522 companies registered at a single address (71-75 Shelton Street, Covent Garden). The distribution's asymmetry is the heart of the problem: 81.36% of addresses host exactly one company, yet only 39.46% of companies sit at such an address. Reasoning at the address level, where nearly every address looks innocuous, systematically misleads; the firm-level, size-biased view is what governs a matched sample. Worse, matching selects for agent addresses rather than against them: agent offices are large commercial buildings, and large commercial buildings hold energy certificates. The median company matched to an EPC premises by exact address shares its registered address with 52 other companies; the register-wide median is two.

The paper's contribution is the artefact itself: its size, its direction, its mechanism, and the evidence base for the cheap filter that removes it. We deliberately do not claim the substantive result that survives the filter as a causal finding. The filtered association (band F odds ratio 2.04, 95% CI 1.39-3.01) is an association among surviving firms in a selected sample, and Section 6 shows that the survival design a researcher would want is not identified with any data that exists today, because the register publishes no dissolved companies. Stating what the data cannot identify, and why, is part of the contribution: the same structural features that produce the artefact (the register describes legal entities as they stand today, at addresses that serve legal rather than economic functions) also bound what any researcher can estimate from this join.

Our findings generalise beyond energy. Any join of a firm register to premises-level data on address, in any country whose company law separates the registered office from the trading premises, inherits this structure. The artefact does not announce itself: the naive regression converges, the standard errors are small, the covariates behave, and the sample is large. Nothing in the output signals that the estimate is dominated by tens of thousands of shell and dormant companies filed at a handful of well-rated office buildings. The only defence is to measure registered-office concentration before matching, and this paper shows exactly how, what the measurement finds, and what breaks when it is skipped.

### 1.1 Relation to the literature

Record linkage has a long formal literature, from the first computerised linkage of vital records [10] through the Fellegi-Sunter decision-theoretic framework [11], its operational refinements [12], and modern treatments of matching pipelines [13,14]. Economics has recently absorbed this toolkit at scale, mostly for linking historical census records [15], with sobering audits: widely used automated methods produce 15% to 37% false links, and those errors are systematically related to sample characteristics rather than random [16]. A parallel statistical literature studies what linkage error does to estimation: mismatches bias regression even at low rates [17], attenuate coefficients in linked files [18,19], and require explicit correction models [20]. In administrative-data research more broadly, linkage error and linkage-induced selection are recognised as first-order threats to validity [21], with documented systematic bias from incomplete linkage [22] and from false matches [23]. Address matching specifically is known to be among the hardest linkage problems because addresses are unstandardised, hierarchical, and reused [24].

Our contribution to this literature is a mechanism that its existing framework anticipates only in part. The canonical model of linkage error is mismatch noise: false links pair unrelated records, which attenuates estimated relationships toward zero [17,18,19]. The registered-office artefact is different in kind. The false matches are not noise; they are correct string matches to a genuinely shared address whose economic meaning differs across firms. They concentrate a specific subpopulation (shells, dormant companies, and agent-administered firms, with distinctive outcome rates) at a specific stratum of the premises distribution (large, modern, highly rated office buildings). The linkage error is therefore correlated with both the regressor and the outcome simultaneously, and the resulting bias is directional and sign-reversing rather than attenuating. Selection on observables [25] and survivorship conditioning [26] are the closest econometric analogues, but here the selection is manufactured by the join itself. The linkage literature does recognise that error need not be random: error correlated with unit characteristics and outcomes is a documented concern, with sensitivity analyses developed for the induced bias [27], audited automated methods that err in ways systematically related to sample characteristics [16], and downstream bias from false matches quantified in applied settings [23]. What is new here is a specific instance of that informative linkage error that, to our knowledge, is undocumented: string-correct matches whose economic meaning is wrong, produced by a size-biased subpopulation of hub addresses concentrated at one stratum of the regressor, whose measured consequence is a sign reversal rather than attenuation. To our knowledge no prior study measures registered-office concentration as a linkage hazard, demonstrates the sign reversal it produces in a downstream estimate, or validates a screening rule against it.

Three lines of work sit closest to this one, and naming the distance to each locates the contribution precisely. The nearest execution of the target join is Crampton, Gilman and Mari [28], who match UK firms (Companies House records via a commercial provider) to business premises and augment them with EPC floor areas before estimating flood effects on firm outcomes, the same join shape as ours, published shortly before this draft. Their design sidesteps the artefact rather than confronting it: they match firm names against the occupier field of a licensed premises product (Ordnance Survey AddressBase, keyed on UPRN), which is the occupancy-based address source Section 7.3 identifies as the highest-value fix, and they neither measure registered-office concentration nor apply an agent filter. Buying the licensed occupier field is the practical alternative to the open-data screening rule this paper validates; our diagnosis explains why that purchase matters, and what a study without it recovers. The second neighbour is official statistics: the Office for National Statistics has documented since 2018 that formation agents register thousands of companies at single addresses, distorting sub-national business demography, and mitigates it by ad hoc exclusion of known addresses [29]. That work establishes the phenomenon at the postcode and count level for demography statistics; it constructs no firm-level, size-biased exposure measure (the 81.36% against 39.46% asymmetry below), analyses no effect on an address join, and validates no threshold. It is the official antecedent for the phenomenon, and it motivates rather than pre-empts the present contribution. The third is the informative-linkage-error literature just cited [16,23,27]: it establishes that non-random linkage error biases estimates, but contains no result in which a size-biased concentration of hub addresses reverses the sign of a downstream coefficient, which is the specific, measured claim of this paper.

On the substantive side, the association that survives the filter connects to the small literature on energy efficiency and credit outcomes. Guin, Korhonen and Moktan [6] provide the household analogue: UK mortgages secured on energy-efficient properties are less frequently in arrears, robust to borrower income and loan-to-value. We find the corporate-premises counterpart (firms at F-rated premises show 2.04 times the odds of an open insolvency process relative to band C), but we present it strictly as a conditional association among survivors, for reasons Section 6 makes precise.

### 1.2 Roadmap

Section 2 describes the institutions: the registered office, the EPC register, and the Gazette. Section 3 documents the data. Section 4 presents the matching design and the concentration measurement, including three measurement findings that any replication will need. Section 5 presents the central result: the same model with and without the concentration filter, and the attenuation path between them. Section 6 states what is not identified with data that exists today. Section 7 draws the implications for administrative-data research, and Section 8 concludes.

## 2. Institutional setting

### 2.1 The registered office

Every UK company must maintain a registered office, the address to which statutory communications and notices may be addressed [30]. The law requires an address for the service of documents; it does not require, and has never required, that the company trade from it. Accountants, solicitors, and formation agents therefore lawfully supply registered-office addresses as a service, and a company's registered office is frequently its agent's office. The Economic Crime and Corporate Transparency Act 2023 tightened the rule to an "appropriate address" at which delivery can be acknowledged, in force from March 2024 [31]; an agent's or other third-party provider's address continues to satisfy the requirement, provided it meets the appropriate-address test, as Companies House guidance makes explicit [32]. The concentration documented in Section 4 is therefore a post-reform measurement, taken from the July 2026 register. Reform has not removed the artefact and is not designed to.

Companies House publishes the register as a free monthly bulk product, the Basic Company Data snapshot [33]. Two properties of this product matter for everything that follows. First, the registered office is the only address it contains; there is no trading-address field. Second, the product is explicitly "a snapshot containing basic company data of live companies on the register" [33]: dissolved companies are absent by construction, a fact whose consequences Section 6.1 quantifies.

### 2.2 The non-domestic EPC register

Energy performance certificates are required in England and Wales when a building is constructed, sold, or let [34]. A non-domestic certificate records an asset rating (a modelled measure of the building's energy performance) banded A+ (net zero or better) through G (worst), the floor area, the address, and increasingly a Unique Property Reference Number (UPRN). The full register is published in bulk [35]. The register describes buildings and transactions, not occupants: no field identifies the occupier, the tenure, or the company registration number of any party. Known quality issues include internal recording errors [36] and measurement error in the ratings themselves [37]; our concern in this paper is orthogonal to both, arising not from the certificates' content but from what an address means on each side of the join.

### 2.3 The Gazette

The Gazette is the United Kingdom's official public record; corporate insolvency events (winding-up orders, administrator appointments, creditors' voluntary liquidation resolutions and appointments) must be notified there [38]. Notices usually, but not always, carry the company registration number, which permits linkage to the register without address matching. We use Gazette notices from 2022-2024 as an alternative outcome source and, more importantly, as the instrument that quantifies register attrition in Section 6.1.

### 2.4 Minimum energy efficiency standards

The Energy Efficiency (Private Rented Property) (England and Wales) Regulations 2015 prohibit letting non-domestic property rated F or G: from 1 April 2018 for new lettings, and from 1 April 2023 for all continuing lettings [39]. Residential-sector evidence shows the standard moved prices of affected properties [40]. Section 6.3 reports what the certificate register can and cannot say about the non-domestic standard.

## 3. Data

Table 1 summarises the four sources. Raw payloads are read in place from their download locations and are never copied or redistributed; download provenance, checksums, and licence terms are recorded in the repository manifest.

Table 1: Data provenance. All row counts computed by the pipeline; licences as published by each source.

| Dataset | Source and licence | Coverage used | Role |
|---|---|---|---|
| Non-domestic EPC register | MHCLG/DESNZ bulk download [35]; Crown copyright, OGL-compatible, obtained under the register's download terms | 1,302,387 certificates, England and Wales, lodged 2012-2026 | Premises attributes: band, floor area, address, UPRN |
| Companies House Basic Company Data | Free bulk product, snapshot 2026-07-01 [33]; Crown copyright, reuse permitted | 5,734,779 companies | Registered addresses, SIC codes, status, incorporation date, accounts category |
| The Gazette | Official public record [38]; OGL v3 (personal-data reuse excluded) | 55,716 corporate insolvency notices, 2022-2024 | Insolvency events; register-attrition measurement |
| ONS energy intensity | UK Environmental Accounts [41]; OGL v3 | 20 SIC sections, 2019 values (TJ per GBP million GVA) | Sectoral energy-intensity covariate |

### 3.1 EPC certificates to premises

The register contains 1,302,387 certificate rows lodged between 2012 and 2026. Field coverage is unusually strong for administrative data: the asset rating and its band are populated for 100.0000% of rows, floor area for 100.0000% (all positive), a BS7666-valid postcode for 99.9991%, and a UPRN for 90.31%. Exactly one certificate carries an implausible inspection date (year 0224, lodged 2024); it is flagged and nulled rather than repaired.

A certificate is one lodged assessment, and a premises can hold many over time, so the analytical unit must be constructed. We key each certificate to a premises identifier: the UPRN where present, otherwise the normalised postcode and address. Deduplication proceeds in two documented steps. First, duplicate certificate numbers are collapsed to the latest lodgement; this removes zero rows, itself a finding, since it establishes that the annual publication files do not overlap. Second, multiple lodgements for the same premises on the same inspection date (re-issues and clerical re-lodgements of a single assessment) are collapsed to the latest, removing 67,017 rows and leaving 1,235,370 certificates. Certificates for the same premises on different inspection dates are distinct observations by design. The premises-level snapshot (latest inspection per premises) contains 985,276 premises, keyed by UPRN for 867,996 and by address for 117,280. The band distribution is C 326,773, D 254,640, B 190,063, E 127,893, A 39,643, G 24,433, F 19,194, A+ 2,637; worse-rated premises are smaller (median floor area 372 m² at band A against 134 m² at band G).

One structural limitation must be stated at the outset: the UPRN cannot support the firm join. Companies House publishes no UPRN, and no open UPRN-to-company crosswalk exists (AddressBase, the UPRN authority, is licensed). The UPRN therefore serves premises identity only, and the firm match must run on postcode and address text.

### 3.2 Companies House

The 2026-07-01 snapshot holds 5,734,779 companies. A usable postcode exists for 98.23%, a non-empty normalised address for 98.92%, and a derivable registered-address key for 98.23% (5,633,517 companies); a primary SIC code for 95.96%. Three address-adjacent fields are measured because Section 4 shows they matter: the structured care-of field is populated for 0.45% of companies, the string "C/O" is written into the address text of 2.78%, and a PO box is recorded for 0.58%. The register contains no dissolved companies: the dissolution-date field is populated for 0 of 5,734,779 rows, and no dissolved status code exists in the file.

### 3.3 Gazette notices

The Gazette sample holds 55,716 corporate insolvency notices: winding-up orders (8,388) and administrator appointments (4,646) spanning January 2022 to December 2024, and creditors' voluntary liquidation (CVL) resolutions (21,165) and liquidator appointments (21,517) covering 2023 only. The non-uniform window is a property of the collection run, not of the Gazette itself, and Section 6.2 traces its analytical consequences. A company registration number is extractable from 65.57% of notices overall, ranging from 99.06% for CVL liquidator appointments to 13.08% for CVL resolutions.

### 3.4 Sectoral energy intensity

Energy intensity by SIC section (terajoules per million pounds of gross value added, 2019, reallocated to final consumer) comes from the ONS Environmental Accounts [41], covering 20 sections; 97.03% of the primary analysis sample carries an intensity value.

## 4. Matching and the concentration measurement

### 4.1 Match tiers

Both address sides are normalised identically (case, punctuation, whitespace, and common abbreviation folding, versioned in the pipeline), and all matching blocks on exact normalised postcode. Two tiers are defined. Tier 1 (T1) requires the full normalised address strings to be identical, which places a company not merely in the same building as a certificate but at the same named floor and unit where one is named. Tier 2 (T2) requires the same street number plus at least one shared alphabetic token, the loosest join a careful analyst might plausibly defend. Section 4.3 rejects T2 on evidence, and every analytical result in this paper uses T1.

Figure 1 traces both sides of the funnel, from raw certificates and raw register rows to the estimation sample; Figure 2 previews the sectoral composition of the sample that emerges. The numbers at each stage appear in the subsections below.

![](figures/Figure_1_matching_funnel.png)

Figure 1. Matching funnel: EPC non-domestic premises to Companies House firms. Panel A, premises side: 1,302,387 certificates lodged 2012-2026; 1,235,370 after deduplication to premises by certificate date; 985,276 distinct premises; 985,274 with a usable postcode and address; 109,183 (11.1%) matched to at least one company on exact normalised address; 101,567 (10.3%) surviving the registered-office concentration filter. Panel B, firm side: 5,734,779 companies on the 2026-07-01 register; 5,633,517 (98.2%) with a usable address; 485,112 (8.5%) matched to an EPC premises; 150,018 (2.6%) in the primary sample (registered address hosting at most 5 companies); 148,594 in the estimation sample. Percentages are of each panel's first row. (`figures/Figure_1_matching_funnel.png`)

### 4.2 Registered-office concentration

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

The distribution is extreme-tailed, and its asymmetry deserves emphasis because it is the cognitive trap. Let $n_k$ denote the number of addresses hosting exactly $k$ companies. The address-level share of single-company addresses is

$$\frac{n_1}{\sum_k n_k} = 81.36\%,$$

so an analyst who inspects addresses concludes that concentration is a fringe phenomenon. But a company samples addresses in proportion to their size: the probability that a randomly chosen company sits at a single-company address is the size-biased quantity

$$\frac{n_1}{\sum_k k\, n_k} = 39.46\%.$$

Four addresses in five look clean; three companies in five are not at such an address. Address-level intuition misleads; firm-level exposure governs every matched sample. Figure 3 displays the full distribution, the share of companies above each hosting threshold, and the identity of the largest hosts, all of which are formation-agent or registered-office-service premises (Appendix Table A1); the largest, 71-75 Shelton Street, Covent Garden, hosts 75,522 companies.

![](figures/Figure_3_regoffice_concentration.png)

Figure 3. The registered-office problem: Companies House records an agent's address, not the trading premises. (a) Complementary CDF of companies per registered address (log-log axes), over 2,732,427 distinct addresses holding 5,633,517 companies; the maximum is 75,522 companies at one address; the dashed line marks the N = 5 exclusion rule. (b) Share of all companies sitting at addresses hosting more than N companies: 60.5% share with at least one other firm, 40.9% sit at addresses hosting more than 5, 23.0% at addresses hosting more than 100. (c) The twelve largest hosting addresses, all formation-agent or registered-office-service premises. One building can appear under several normalised strings (71-75 Shelton Street appears twice), so these figures are conservative; postcode-level concentration reaches 88,424 companies in WC2H 9JQ. (`figures/Figure_3_regoffice_concentration.png`)

### 4.3 Three measurement findings

Three findings from the measurement stage pre-empt the natural objections to the design, and each is a result a replication in any other register should expect.

First, the register's structured agent indicator is useless. The care-of field, the natural flag for "this is someone else's address", is populated for 0.45% of companies, and for exactly 1 of the 75,522 companies registered at Shelton Street. Filers instead write "C/O" into the address text itself (2.78% of companies, six times the structured field), which is still far too few to identify agent addresses: the fields capture neither the largest hosting operations nor the bulk of agent-administered companies. Agent status must be inferred from measured concentration; it cannot be read from any field.

Second, string-level concentration understates true concentration, so our filter and all reported figures are conservative. The same building appears under multiple normalised strings: 71-75 Shelton Street appears both as its full Covent Garden form (75,522 companies) and as a shorter variant (11,849). Postcode-level concentration, which unions string variants within a postcode, reaches 88,424 companies in WC2H 9JQ against the string-level maximum of 75,522. We filter on string-level concentration because it is the unit the match operates on, and we note that every concentration number in this paper is a lower bound on building-level hosting.

Third, the looser match tier fails an internal consistency test and is rejected. T2 (same postcode, same street number, one shared token) generates 1,815,202 pairs against T1's 485,517, and the shared-token requirement removes only 0.153% of postcode-and-number candidates, so T2 is effectively a postcode-plus-number join. Where both the certificate address and the registered address name a floor, they can be checked against each other: among T2 pairs with a floor named on both sides, 81.88% name different floors (316,874 of 386,976). The certificate rates space the company does not occupy. For T1 the same figure is 0.00% (0 of 6,560), by construction. Because only 5.31% of certificate addresses and 5.35% of registered addresses name a floor at all, the 81.88% is a lower bound on building-level mismatch within T2; the test cannot see mismatches the strings do not expose. Sub-unit ambiguity persists even within exact matching's reach: across all matched pairs, 12.14% pair a sub-unit certificate, 5.52% pair a sub-unit certificate with a registered address naming no unit, and 119,015 pairs name different units on the two sides. T1 resolves all named-unit conflicts by construction; nothing resolves unnamed ones.

### 4.4 Match rates

Table 3 reports the tiers. T1 matches 109,183 premises (11.08% of the 985,274 matchable) to 485,112 companies (8.46% of the register). Adding T2 would roughly double both rates (22.78% of premises, 22.64% of companies), which is precisely the temptation the floor test forecloses: the additional pairs are dominated by firms placed in buildings, and on floors, they do not occupy. As an outer bound, 85.89% of premises share a postcode with at least one company, so postcode-only joins, which some applied work resorts to, would manufacture almost universal but meaningless coverage.

Table 3: Match tiers. Premises rates are of 985,274 matchable premises; company rates are of the 5,734,779-company register.

| Tier | Rule | Pairs | Premises | % premises | Companies | % register |
|---|---|---:|---:|---:|---:|---:|
| T1 exact | identical normalised address | 485,517 | 109,183 | 11.08 | 485,112 | 8.46 |
| T2 number | same street number + shared token | 1,815,202 | 134,412 | 13.64 | 868,338 | 15.14 |
| T1 or T2 | union | 2,300,719 | 224,487 | 22.78 | 1,298,385 | 22.64 |
| Bound | premises whose postcode hosts any company | | 846,253 | 85.89 | | |

### 4.5 The primary analysis sample

The primary sample imposes two conditions jointly: a T1 exact-string match, and a registered address hosting at most five companies. Both are necessary. T1 alone still matches a firm to its agent's building whenever the agent's address string is written identically on both sides, which for large agent offices it systematically is. Formally, with $c(a)$ the number of companies registered at address $a$, the sample keeps matched pairs with $c(a_i) \le N$ at $N = 5$; Section 5.5 shows the estimates are stable for any $N \le 5$ and degrade monotonically as $N$ grows, so the choice is evidence-based rather than tuned. The primary sample contains 150,018 companies at 101,567 premises (2.62% of the register; 10.31% of EPC premises); requiring non-missing band, SIC, floor area, and age leaves an estimation sample of 148,594. Appendix Table A3 reports the sample's construction at every threshold.

### 4.6 The matched sample is selected, and the selection is the point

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

The penultimate row records the paper's most consequential measurement: the median T1-matched firm shares its registered address with 52 companies, against a register-wide median of two. The exact join, the tier a careful analyst would trust most, concentrates agent-hosted firms twenty-six-fold at the median relative to the register. The reason is mechanical: EPC premises are commercial buildings, and agent offices are commercial buildings with certificates. Exact address matching is therefore a magnet for exactly the addresses that poison the estimand, and the share of matched firms at addresses hosting more than five companies rises from 40.20% register-wide to 69.08% under T1. The filter reverses this: by construction 0.00% of the primary sample sits at such addresses.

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

The primary sample is shops, pubs, restaurants, and hotels: accommodation and food service rises from 5.48% of the register to 20.29% of the sample, wholesale and retail from 13.70% to 22.50%, while professional services fall from 11.74% to 5.36% and information and communication from 8.59% to 3.20%. The pattern has a simple economics: a firm appears in this sample when its registered office is its trading premises, which happens precisely for owner-operated businesses with customer-facing premises. Professional-services and IT firms register at their accountant's address or operate from home, and drop out. The sample is also younger (median 5.00 against 5.86 years), more micro-entity (33.12% against 32.43%), less dormant (7.16% against 11.42%), and less likely to file full accounts (1.31% against 1.51%) than the register. Every estimate in Section 5 is an estimate for this population: owner-occupied, premises-based small firms, not UK companies at large. We regard the composition table as part of the estimand statement, in the spirit of treating selection as specification [25], and Figure 2 shows the band composition the sample inherits by sector.

![](figures/Figure_2_band_by_sector.png)

Figure 2. EPC asset-rating band composition by SIC section, primary matched sample (exact address match; registered address hosting at most 5 companies). Horizontal bars give the within-section percentage of matched premises in each band A to G; sections are ordered by combined D to G share (worst-rated first) and sections with fewer than 500 matched premises are omitted; n per section in the label. Companies House administrative SIC codes are shown as their own categories (Dormant 99999; Residents' property management 98000; Non-trading 74990) rather than forced into the SIC 2007 section they map to by division. (`figures/Figure_2_band_by_sector.png`)

A coding trap discovered here is worth recording, because it will bite any user of these SIC codes. Companies House code 99999 means "Dormant Company", and 98000 means "Residents' property management"; mapped naively by SIC 2007 division, they land in section U (extraterritorial organisations) and section T (household employers) respectively, silently labelling more than 38,000 dormant shells as extraterritorial bodies and roughly 59,000 flat-management companies as household employers. Genuine extraterritorial bodies (code 99000) number 248 on the register. The pipeline assigns these codes their own explicit categories, and Figure 2 displays them as such.

## 5. Results

### 5.1 Outcome and specification

The outcome is an open insolvency process recorded on the 2026-07-01 register: a company status of liquidation, administration, receivership, voluntary arrangement, or related codes. Section 6.1 explains why this, and not a hazard of failure, is the identified estimand. The specification is a logistic regression with band C (the modal band) as reference:

$$\Pr(Y_i = 1 \mid \mathbf{x}_i) \;=\; \Lambda\!\Big(\alpha \;+\; \sum_{b \ne \mathrm{C}} \beta_b\, \mathbb{1}[B_i = b] \;+\; \gamma \log A_i \;+\; \delta\, T_i \;+\; \boldsymbol{\eta}^{\prime}\mathbf{s}_i \;+\; \boldsymbol{\lambda}^{\prime}\mathbf{p}_i\Big),$$

where $\Lambda(u) = (1+e^{-u})^{-1}$, $B_i$ is the premises' asset-rating band, $A_i$ the floor area in m², $T_i$ the firm's age in years, $\mathbf{s}_i$ SIC-section indicators (with the administrative codes as their own categories), and $\mathbf{p}_i$ postcode-area indicators (105 levels).

Two estimation decisions respond to problems the data forced, and both are reported because silently absorbing them corrupted earlier runs. First, band A+ contains 101 firms and 0 events in the primary sample: perfect separation, under which the maximum-likelihood estimate does not exist [42]. Penalised likelihood is the standard remedy [43]; we instead pool A+ into A for estimation (preserving A+ in all descriptive counts), because a band with no events cannot support a coefficient of its own and the pooled scale keeps every model comparable. By the same pre-specified rule, categorical levels with fewer than 100 observations or zero events are pooled into an explicit other category (affected: SIC sections B and O, postcode area TD). Second, models are fitted by iteratively reweighted least squares with convergence asserted; the fitting routine withholds all coefficients from any model that fails to converge. In an earlier run, separation caused five of seven models to report coefficients despite silent non-convergence, with erratic band-G odds ratios that moved from 0.81 to 3.35 across thresholds; those numbers were discarded, the cause diagnosed, and the guard added. Event rates are low (0.888% in the primary sample, 1 in 113), within the range where the logit remains serviceable but rare-events caveats apply [44].

### 5.2 Descriptive gradient

Table 6 reports the unadjusted rates in the primary sample. The raw gradient already runs the expected way: 0.706% at band A rising to 1.609% at band F, with band G imprecise on 31 events.

Table 6: Open insolvency by band, primary sample (150,018 firms; register status at 2026-07-01).

| Band | n | Events | Rate (%) |
|---|---:|---:|---:|
| A+ | 101 | 0 | 0.000 |
| A | 2,835 | 20 | 0.706 |
| B | 27,219 | 213 | 0.783 |
| C | 55,176 | 422 | 0.765 |
| D | 40,797 | 396 | 0.971 |
| E | 19,383 | 215 | 1.109 |
| F | 2,175 | 35 | 1.609 |
| G | 2,332 | 31 | 1.329 |

### 5.3 M1: the filtered model

Table 7 reports the primary model. The adjusted gradient is monotone from A through F: band A firms show roughly half the odds of an open insolvency process relative to band C (odds ratio 0.527), bands D and E rise significantly (1.231 and 1.404), and band F reaches 2.042 (95% CI 1.385-3.009, $p = 3.1 \times 10^{-4}$). Band G, with 2,332 firms and 31 events, is imprecise and not distinguishable from C. Larger and older firms are more likely to be in an open process, which is consistent with larger and older firms taking longer to liquidate; that is exactly the survivorship channel dissected in Section 6.1, operating inside the estimate.

Table 7: M1, open insolvency, primary sample. Logit, reference band C; controls SIC section, log floor area, age, postcode area. n = 148,594; 1,131 events; pseudo-R² = 0.1075.

| Term | Odds ratio | 95% CI | p |
|---|---:|---|---:|
| Band A | 0.527 | 0.327-0.851 | 0.0087 |
| Band B | 0.928 | 0.774-1.113 | 0.423 |
| Band C | reference | | |
| Band D | 1.231 | 1.057-1.434 | 0.0075 |
| Band E | 1.404 | 1.170-1.686 | 0.00027 |
| Band F | 2.042 | 1.385-3.009 | 0.00031 |
| Band G | 1.337 | 0.843-2.121 | 0.218 |
| log floor area (m²) | 1.272 | 1.212-1.335 | 2.8e-22 |
| Age (years) | 1.039 | 1.036-1.042 | 8.8e-143 |

Figure 4 displays the unadjusted rates, the adjusted odds ratios, and the sensitivity path that the next two subsections quantify.

![](figures/Figure_4_insolvency_by_band.png)

Figure 4. Open insolvency by EPC asset-rating band (association among survivors, not a hazard; see Section 6.1). (a) Unadjusted share of primary-sample firms in an open insolvency process on the 2026-07-01 register, by band, with Wilson 95% intervals and n per band. (b) Adjusted odds ratios versus band C from M1 (logit, n = 148,594, 1,131 events; controls SIC section, log floor area, age, postcode area), 95% CIs, log scale: monotone A to F, band F 2.04 (1.39-3.01). (c) Sensitivity to the exclusion rule: band A and band F odds ratios as the threshold N is relaxed from 1 to no filter. The gradient is stable for N of 5 or less, attenuates monotonically as agent addresses are admitted, and inverts entirely without the filter (band A 2.62, band F 0.63). (`figures/Figure_4_insolvency_by_band.png`)

### 5.4 M4: the identical model without the filter

Table 8 contains the paper's central result. M4 estimates the same specification on all T1 matches with no concentration filter: n = 476,437, with 10,625 events, an event rate of 2.230%, roughly three times the primary sample's. Every band coefficient is precisely estimated, and the gradient is inverted: band A firms appear 2.621 times more likely to be in an open insolvency process than band C ($p = 4.5 \times 10^{-78}$), band B 1.866 times, while band F appears protective at 0.625 ($p = 2.1 \times 10^{-4}$).

Table 8: M4, open insolvency, all T1 matches, no concentration filter. Identical specification and controls to M1. n = 476,437; 10,625 events (2.230%).

| Term | Odds ratio | 95% CI | p |
|---|---:|---|---:|
| Band A | 2.621 | 2.369-2.899 | 4.5e-78 |
| Band B | 1.866 | 1.760-1.978 | 2.3e-97 |
| Band C | reference | | |
| Band D | 1.480 | 1.399-1.566 | 3.2e-42 |
| Band E | 1.154 | 1.068-1.247 | 0.00028 |
| Band F | 0.625 | 0.488-0.802 | 0.00021 |
| Band G | 1.564 | 1.278-1.916 | 1.5e-05 |

The mechanism assembled in Section 4 explains every feature of this table. Agent offices are large, modern, well-rated office buildings (bands A and B), and they host tens of thousands of shell, dormant, and agent-administered companies whose open-insolvency rates are high; the tripled event rate is the signature of that population entering the sample. Matching attributes the agent building's certificate to every company filed there, so efficiency appears to predict distress, in the wrong direction, with enormous precision: the sample is large and the contamination is systematic rather than noisy. Nothing in the regression output distinguishes Table 8 from a genuine finding. The standard errors are small because the artefact is real, in the data; it is simply not about energy.

### 5.5 The threshold path from M1 to M4

If the contamination story is right, relaxing the threshold $N$ should attenuate the true gradient smoothly as agent addresses are progressively admitted, and it does. Table 9 traces the band A and band F odds ratios as $N$ moves from 1 to no filter.

Table 9: Threshold sensitivity. Each row is the M1 specification estimated on T1 matches at registered addresses hosting at most N companies.

| N | n | Events | Rate (%) | Band A OR | Band F OR |
|---|---:|---:|---:|---:|---:|
| 1 | 70,392 | 500 | 0.710 | 0.485 | 1.879 |
| 2 | 108,117 | 775 | 0.717 | 0.415 | 1.695 |
| 3 | 128,102 | 927 | 0.724 | 0.506 | 1.619 |
| 5 (primary) | 148,594 | 1,131 | 0.761 | 0.527 | 2.042 |
| 10 | 172,233 | 1,405 | 0.816 | 0.844 | 1.729 |
| 25 | 203,268 | 1,827 | 0.899 | 0.906 | 1.328 |
| 50 | 236,820 | 2,399 | 1.013 | 0.751 | 1.148 |
| 100 | 283,972 | 3,358 | 1.183 | 0.790 | 1.052 |
| No filter | 476,437 | 10,625 | 2.230 | 2.621 | 0.625 |

Three properties matter. The gradient is stable for $N \le 5$: band A between 0.42 and 0.53, band F between 1.62 and 2.04, with the event rate essentially flat, so the primary threshold is not a knife-edge. From $N = 10$ the band F odds ratio attenuates monotonically toward one (1.73, 1.33, 1.15, 1.05) while the event rate climbs as agent-hosted firms accumulate, exactly the signature of progressive contamination by a population whose outcomes do not depend on the building's rating. And only with no filter at all does the gradient invert. $N \le 5$ is therefore not a tuned choice: any $N \le 10$ gives the same qualitative answer, the attenuation is monotone in $N$ as contamination predicts, and the inversion requires admitting the extreme tail.

### 5.6 Robustness

Table 10 collects variants. Restricting the outcome to terminal insolvency processes only (M1s) leaves the gradient intact (band F 2.009). Excluding dormant and non-trading shells from the primary sample (M4b) changes nothing (band F 2.041), confirming that within the filtered sample the shells that drive M4 are already gone. Adding sectoral energy intensity without section fixed effects (M5) leaves the bands stable (band F 2.133) and estimates the intensity main effect at 1.087 (95% CI 1.033-1.144, $p = 0.00125$): firms in more energy-intensive sectors are more likely to be in an open process. With only 20 sections there are too few clusters to cluster standard errors on, so M5 is indicative only. With section fixed effects retained (M6), the intensity main effect is absorbed, deliberately: energy intensity is a section-level regressor, and an earlier specification that included both returned $z = 0.00$ with an infinite confidence interval, the collinearity signature, and was removed rather than reported. All six band-by-intensity interactions in M6 are null (band F by intensity odds ratio 0.921, $p = 0.621$; band E 1.084, $p = 0.311$): no evidence that the efficiency gradient steepens with sectoral energy intensity.

Table 10: Robustness, band odds ratios versus band C.

| Model | Band A | Band D | Band E | Band F |
|---|---:|---:|---:|---:|
| M1 primary (n = 148,594; 1,131 events) | 0.527 | 1.231 | 1.404 | 2.042 |
| M1s terminal insolvency only (n = 148,594; 1,048 events) | 0.405 | 1.208 | 1.385 | 2.009 |
| M4b excluding dormant/non-trading (n = 146,564; 1,113 events) | 0.507 | 1.210 | 1.390 | 2.041 |
| M5 with sector energy intensity, no section FE (n = 145,567) | 0.574 | 1.224 | 1.443 | 2.133 |
| M6 band-by-intensity interactions, section FE (n = 145,567) | 0.505 | 1.213 | 1.398 | 2.066 |

### 5.7 Gazette-event outcomes: honest nulls

Replacing the register-status outcome with Gazette notices yields nulls that are informative about power, not about the gradient. M2 (any 2023 notice; 112 events in the estimation sample) and M3 (winding-up or administration, 2022-2024; 261 events) show no significant band coefficients (M2 band E odds ratio 1.223, $p = 0.480$; band F 0.648, $p = 0.669$; M3 band E 1.038, $p = 0.847$). Floor area and age remain significant in both, confirming the models estimate something. The event counts explain the nulls: after the register attrition quantified in Section 6.1, only 113 of 150,018 primary-sample firms carry a 2023 notice (1 in 1,328), and 263 carry a 2022-2024 winding-up or administration notice (1 in 570). These outcomes are underpowered by construction, and we report them as such rather than as evidence against the M1 association.

## 6. What is not identified

The results above are cross-sectional associations among firms alive on the 2026 register, in a sample selected as characterised in Section 4.6. Three designs a reader will want are not identified with data that exists today. We state each as a finding about the data-generating institutions, with the measurement that establishes it, because these boundaries are as much a part of the artefact's anatomy as the inversion itself.

### 6.1 Survival is not identified: the register deletes its dead

The natural design is a hazard model: does premises efficiency predict subsequent firm failure? It cannot be estimated from this join, for a structural reason. The Basic snapshot contains only live companies [33]: the dissolution-date field is populated for 0 of 5,734,779 rows. The snapshot is also the only source of registered addresses, and the address is the only linkage key to a premises. The two facts compound: every company dissolved before 2026-07-01 is absent from the risk set and from the event count simultaneously, and no substitute address source can recover it. Both sides of any hazard regression are conditioned on survival to the snapshot date.

The Gazette linkage quantifies the attrition and shows it is not random. Table 11 reports link rates of 2022-2024 insolvency notices to the 2026 register, given an extractable company number.

Table 11: Gazette notices, 2022-2024, and linkage to the 2026-07-01 register.

| Event type | Window | Notices | Number extracted (%) | Linked | Link rate given number (%) |
|---|---|---:|---:|---:|---:|
| Winding-up order | 2022-2024 | 8,388 | 96.85 | 6,459 | 79.51 |
| Administrator appointment | 2022-2024 | 4,646 | 93.11 | 2,008 | 46.42 |
| CVL liquidator appointment | 2023 only | 21,517 | 99.06 | 6,719 | 31.52 |
| CVL resolution | 2023 only | 21,165 | 13.08 | 777 | 28.07 |
| All | 2022-2024 | 55,716 | 65.57 | 15,963 | 43.69 |

Compulsory liquidations, which take longest to close, survive on the register at 79.51%; creditors' voluntary liquidations, the modal SME insolvency route, at 31.52%. A hazard model on this risk set would estimate the hazard of slow insolvency among survivors. The bias has a knowable direction: if low-rated premises raise failure risk, firms at low-rated premises are more likely to have failed and dissolved, hence more likely to be absent, so the surviving gradient is attenuated and the M1 estimates are conservative with respect to sign. But a bounded-bias association is not a hazard, and we do not present it as one.

This is not fixable with any data that exists. Companies House publishes no historical snapshots; they cannot be bought, archived copies do not exist, and the register state of, say, 2022 was never published in bulk. Identification requires a panel of snapshots accumulated forward: monthly capture began in July 2026, a company present in month $t$ and absent in month $t+1$ having dissolved in between, and the design becomes estimable after roughly 12 to 24 months of accumulation. Every month without capture is a month of panel no one can ever recover: survivorship conditioning of exactly the kind long recognised in finance [26] is here hard-wired into the data publication regime itself.

### 6.2 The 2021-2024 energy shock: no pre-period exists

The second natural design interacts premises efficiency with sectoral energy intensity in a difference-in-differences around the 2021-2024 energy price shock. It cannot be estimated: the Gazette collection window opens in January 2022, and the shock began in late 2021. There is no pre-shock observation, hence no pre-trend and no difference to difference; the CVL series' 2023-only coverage compounds the problem by making even the within-shock window non-uniform across event types. What is computable is the cross-section: M5's intensity main effect (odds ratio 1.087) and M6's uniformly null band-by-intensity interactions, reported in Section 5.6 with their caveats. Extending the Gazette pull back to 2015 is feasible within the publisher's fair-use terms and would recover a pre-period for future work, though for the 2021 shock specifically the pre-period would remain thin.

### 6.3 MEES: a real break the register cannot attribute

The minimum energy efficiency standard prohibited new lettings of F and G rated non-domestic property from April 2018 [39]. The certificate register shows a sharp compositional break exactly there: among certificates lodged for letting transactions (570,405 certificates, 46.17% of the register), the F and G share falls from 10.41% in 2017 to 3.61% in 2018, and roughly halves again across the April 2023 all-lettings deadline (1.048% in 2022 to 0.579% in 2023; Appendix Table A4). The break is real, computed, and correctly timed, and the residential literature shows MEES capable of moving market outcomes [40].

It nonetheless identifies no effect on firms, and we decline to model it. First, the collapse is mechanically consistent with compliance itself: an F or G property may not be let, so F and G letting certificates stop being lodged; it is equally consistent with selective non-lodgement and with re-assessment to clear the threshold, and the register cannot separate the three. Second, the register records certificates, not tenancies: there is no tenancy start date and no landlord or tenant identity. Third, a firm-level design would need to know which matched firm is the landlord and which the occupier; Companies House provides neither. The break is reported as descriptive evidence that the standard bound, and nothing more.

## 7. Implications for administrative-data research

### 7.1 The general failure mode

The registered-office artefact is not an energy result and not a UK curiosity. It arises whenever three conditions hold: a firm register records a legal address that need not be the economic location; a premises dataset records attributes of locations; and the join key is the address. The conditions are met by business-rates records, flood and climate exposure maps, pollution registers, land-registry data, broadband and infrastructure coverage, and premises-level energy data, joined to any company register in any jurisdiction whose law permits registered-office services. The failure mode differs fundamentally from classical linkage error. Random mismatch attenuates [17,18]; audited automated linkage errs at 15% to 37% with systematic but bounded consequences [16]. Here the erroneous links are string-perfect matches whose economic meaning is wrong, they concentrate a distinct subpopulation at a distinct stratum of the premises distribution, and the induced bias is directional, sign-reversing, and arbitrarily significant in large samples. No goodness-of-fit statistic, no standard error, and no match-rate audit flags it, because the linkage is textually correct. Only measurement of the register's address-concentration structure reveals it.

### 7.2 A checklist for register-to-premises joins

The pipeline behind this paper suggests a verification protocol cheap enough to be unconditional. First, measure concentration before matching: compute companies per address over the whole register and report both the address-level and the firm-level (size-biased) distributions; the gap between 81.36% and 39.46% is the single most informative pair of numbers in this paper. Second, do not trust structured agent fields: the care-of field marks 1 of 75,522 companies at the largest agent address, and agent status must be inferred from concentration. Third, exploit internal consistency tests before adopting a loose tier: where both sides name a floor or unit, check agreement; our loosest defensible-looking tier failed at 81.88%. Fourth, filter on concentration and report the entire threshold path, not a single cut: monotone attenuation toward the naive estimate is the signature that distinguishes contamination from fragility. Fifth, state the estimand the surviving sample supports: report composition shifts against the register, as in Table 5, in the abstract and not only in a limitations section. Sixth, treat estimation pathologies as reportable events: separation [42], silent non-convergence, and section-level collinearity each corrupted an intermediate run of this study, and each is invisible if software output is transcribed uncritically. Seventh, archive register snapshots now: a register that deletes its dead cannot support survival analysis retrospectively, and the panel accumulates only forward.

### 7.3 The highest-value fix

Every step above bounds error; none scores it. The single most valuable addition for this class of study is an independent, occupancy-based address source. For the UK, the Valuation Office Agency's non-domestic rating list is open, records rateable occupiers per hereditament, and would permit both a scored precision rate for the match (replacing our lower bounds) and a direct test of the registered-office-equals-trading-premises assumption that defines the estimand. A licensed occupier source achieves the same end and has already been used at scale: Crampton, Gilman and Mari [28] match firms to premises through the occupier field of Ordnance Survey AddressBase, keyed on UPRN, and thereby avoid the artefact this paper documents without needing to measure it. Licensing that field is the practical, paid alternative to the open-data screening rule validated here; the screening rule exists precisely for researchers who cannot license it, and the diagnosis in this paper explains what a naive open-data join recovers in its place. A UPRN on the company register would be better still, but no open UPRN-to-company crosswalk exists, and the UPRN authority's licensing currently forecloses that route; 90.31% of certificates already carry a UPRN with nothing on the company side to meet it. Regulators designing register reforms could remove this entire class of artefact with one field.

### 7.4 Reporting the traps

A paper about administrative-data traps should disclose the traps it fell into. Three from this study: the SIC placeholder codes 99999 and 98000 mislabel roughly 97,000 companies if mapped by division (Section 4.6); perfect separation in a zero-event band caused five of seven models in an early run to report silently non-converged coefficients, cured by asserting convergence and withholding coefficients otherwise (Section 5.1); and a section-level covariate entered alongside section fixed effects produced a zero z-statistic and an infinite confidence interval before being diagnosed (Section 5.6). None of these is exotic. They are the ordinary texture of register data, and reporting them is cheaper than letting the next study rediscover them.

## 8. Conclusion

Joining a firm register to premises data on address is one of the most natural operations in modern applied economics, and one of the most dangerous. In the universe of English and Welsh non-domestic energy certificates and the complete UK company register, the naive join produces a precisely estimated efficiency-distress gradient that is upside down: band A premises appear to triple insolvency odds while band F protects, at $p < 10^{-77}$, because the register's addresses are legal artefacts and a single agent address can host 75,522 companies. One measured filter, dropping matches at registered addresses hosting more than five companies, restores a monotone gradient (band A 0.53 to band F 2.04) that is stable across every threshold up to the point where agent addresses re-enter, attenuates monotonically as they do, and inverts only when the tail is fully admitted.

The mechanism is now measured rather than suspected: 81.36% of addresses host one company but only 39.46% of companies sit at one; exact matching selects for agents, raising the median address-sharing from 2 to 52; the register's own agent flag marks almost none of it; and the loosest common match tier places four in five testable firms on the wrong floor. The estimand that survives is honest but narrow: owner-occupied, premises-based small firms, among whom premises efficiency and open insolvency are robustly associated, as a cross-sectional fact about survivors. The designs everyone wants next, survival, the energy-shock difference-in-differences, and MEES incidence, are not identified by any data that currently exists, and we have shown exactly which institutional features (a register that deletes its dead, an event archive with no pre-period, certificates without tenancies) would have to change, or be accumulated forward, to identify them. Until then, the artefact documented here is the first thing any firm-premises join should be tested against, and the tests are cheap relative to the cost of publishing one.

## Data and code availability

All data sources are open or freely downloadable under the licences cited in Table 1; raw payloads are read in place and not redistributed, per the EPC register's download terms. The full pipeline (parsing, matching, concentration measurement, estimation, and figures) is versioned Python, rebuilds from scratch in under six minutes, and reproduces every number in this manuscript; machine-readable outputs accompany the code.

## Declaration of competing interest

None.

## References

[1] Einav, L., and Levin, J. (2014). Economics in the age of big data. *Science*, 346(6210), 1243089. https://doi.org/10.1126/science.1243089

[2] Jarmin, R. S. (2019). Evolving measurement for an evolving economy: thoughts on 21st century US economic statistics. *Journal of Economic Perspectives*, 33(1), 165-184. https://doi.org/10.1257/jep.33.1.165

[3] Eichholtz, P., Kok, N., and Quigley, J. M. (2010). Doing well by doing good? Green office buildings. *American Economic Review*, 100(5), 2492-2509. https://doi.org/10.1257/aer.100.5.2492

[4] Fuerst, F., and McAllister, P. (2011). Green noise or green value? Measuring the effects of environmental certification on office values. *Real Estate Economics*, 39(1), 45-69. https://doi.org/10.1111/j.1540-6229.2010.00286.x

[5] Fuerst, F., McAllister, P., Nanda, A., and Wyatt, P. (2015). Does energy efficiency matter to home-buyers? An investigation of EPC ratings and transaction prices in England. *Energy Economics*, 48, 145-156. https://doi.org/10.1016/j.eneco.2014.12.012

[6] Guin, B., Korhonen, P., and Moktan, S. (2022). Risk differentials between green and brown assets? *Economics Letters*, 213, 110320. https://doi.org/10.1016/j.econlet.2022.110320

[7] Allcott, H., and Greenstone, M. (2012). Is there an energy efficiency gap? *Journal of Economic Perspectives*, 26(1), 3-28. https://doi.org/10.1257/jep.26.1.3

[8] Sharman, J. C. (2010). Shopping for anonymous shell companies: an audit study of anonymity and crime in the international financial system. *Journal of Economic Perspectives*, 24(4), 127-140. https://doi.org/10.1257/jep.24.4.127

[9] Findley, M. G., Nielson, D. L., and Sharman, J. C. (2014). *Global Shell Games: Experiments in Transnational Relations, Crime, and Terrorism*. Cambridge University Press. https://doi.org/10.1017/CBO9781107337848

[10] Newcombe, H. B., Kennedy, J. M., Axford, S. J., and James, A. P. (1959). Automatic linkage of vital records. *Science*, 130(3381), 954-959. https://doi.org/10.1126/science.130.3381.954

[11] Fellegi, I. P., and Sunter, A. B. (1969). A theory for record linkage. *Journal of the American Statistical Association*, 64(328), 1183-1210. https://doi.org/10.1080/01621459.1969.10501049

[12] Jaro, M. A. (1989). Advances in record-linkage methodology as applied to matching the 1985 census of Tampa, Florida. *Journal of the American Statistical Association*, 84(406), 414-420. https://doi.org/10.1080/01621459.1989.10478785

[13] Christen, P. (2012). *Data Matching: Concepts and Techniques for Record Linkage, Entity Resolution, and Duplicate Detection*. Springer. https://doi.org/10.1007/978-3-642-31164-2

[14] Herzog, T. N., Scheuren, F. J., and Winkler, W. E. (2007). *Data Quality and Record Linkage Techniques*. Springer. https://doi.org/10.1007/0-387-69505-2

[15] Abramitzky, R., Boustan, L., Eriksson, K., Feigenbaum, J., and Pérez, S. (2021). Automated linking of historical data. *Journal of Economic Literature*, 59(3), 865-918. https://doi.org/10.1257/jel.20201599

[16] Bailey, M. J., Cole, C., Henderson, M., and Massey, C. (2020). How well do automated linking methods perform? Lessons from US historical data. *Journal of Economic Literature*, 58(4), 997-1044. https://doi.org/10.1257/jel.20191526

[17] Neter, J., Maynes, E. S., and Ramanathan, R. (1965). The effect of mismatching on the measurement of response errors. *Journal of the American Statistical Association*, 60(312), 1005-1027. https://doi.org/10.2307/2283401

[18] Scheuren, F., and Winkler, W. E. (1993). Regression analyses of data files that are computer matched. *Survey Methodology*, 19(1), 39-58. https://www150.statcan.gc.ca/n1/pub/12-001-x/1993001/article/14476-eng.pdf

[19] Lahiri, P., and Larsen, M. D. (2005). Regression analysis with linked data. *Journal of the American Statistical Association*, 100(469), 222-230. https://doi.org/10.1198/016214504000001277

[20] Ridder, G., and Moffitt, R. (2007). The econometrics of data combination. In *Handbook of Econometrics*, vol. 6B, ch. 75, 5469-5547. Elsevier. https://doi.org/10.1016/S1573-4412(07)06075-8

[21] Harron, K., Dibben, C., Boyd, J., Hjern, A., Azimaee, M., Barreto, M. L., and Goldstein, H. (2017). Challenges in administrative data linkage for research. *Big Data & Society*, 4(2). https://doi.org/10.1177/2053951717745678

[22] Bohensky, M. A., Jolley, D., Sundararajan, V., Evans, S., Pilcher, D. V., Scott, I., and Brand, C. A. (2010). Data linkage: a powerful research tool with potential problems. *BMC Health Services Research*, 10, 346. https://doi.org/10.1186/1472-6963-10-346

[23] Harron, K., Wade, A., Gilbert, R., Muller-Pebody, B., and Goldstein, H. (2014). Evaluating bias due to data linkage error in electronic healthcare records. *BMC Medical Research Methodology*, 14, 36. https://doi.org/10.1186/1471-2288-14-36

[24] Comber, S., and Arribas-Bel, D. (2019). Machine learning innovations in address matching: a practical comparison of word2vec and CRFs. *Transactions in GIS*, 23(2), 334-348. https://doi.org/10.1111/tgis.12522

[25] Heckman, J. J. (1979). Sample selection bias as a specification error. *Econometrica*, 47(1), 153-161. https://doi.org/10.2307/1912352

[26] Brown, S. J., Goetzmann, W., Ibbotson, R. G., and Ross, S. A. (1992). Survivorship bias in performance studies. *Review of Financial Studies*, 5(4), 553-580. https://doi.org/10.1093/rfs/5.4.553

[27] Di Consiglio, L., and Tuoto, T. (2018). When adjusting for the bias due to linkage errors: a sensitivity analysis. *Statistical Journal of the IAOS*, 34(4), 589-597. https://doi.org/10.3233/SJI-170377

[28] Crampton, B., Gilman, R.-H., and Mari, R. (2026). Staying afloat: the impact of flooding on UK firms. Bank of England Staff Working Paper, 5 June 2026. https://www.bankofengland.co.uk/working-paper/2026/staying-afloat-the-impact-of-flooding-on-uk-firms

[29] Office for National Statistics. Multiple business registrations at a single postcode, UK (methodology notes 2018 and 2019; article 2023). https://www.ons.gov.uk/businessindustryandtrade/business/activitysizeandlocation/articles/multiplebusinessregistrationsatasinglepostcodeuk/2023

[30] Companies Act 2006, c. 46, s. 86 (registered office, as substituted by the Economic Crime and Corporate Transparency Act 2023, s. 28). https://www.legislation.gov.uk/ukpga/2006/46/section/86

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

[42] Albert, A., and Anderson, J. A. (1984). On the existence of maximum likelihood estimates in logistic regression models. *Biometrika*, 71(1), 1-10. https://doi.org/10.1093/biomet/71.1.1

[43] Heinze, G., and Schemper, M. (2002). A solution to the problem of separation in logistic regression. *Statistics in Medicine*, 21(16), 2409-2419. https://doi.org/10.1002/sim.1047

[44] King, G., and Zeng, L. (2001). Logistic regression in rare events data. *Political Analysis*, 9(2), 137-163. https://doi.org/10.1093/oxfordjournals.pan.a004868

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

The pipeline comprises four numbered scripts: certificate parsing and premises keying; matching and concentration measurement; linkage, descriptives, and estimation; figures. A clean rebuild takes 5 minutes 51 seconds on a laptop. Address-normalisation rules are versioned and written into the intermediate files' metadata; a cache built by an older rule is rebuilt rather than silently reused. Fifty-pair hand-audit samples per match tier are exported alongside the machine-readable statistics; inspection of these samples is what surfaced the floor-disagreement diagnostic of Section 4.3. Every number in this manuscript traces to a machine-readable output committed with the code.
