# Response to reviewers

Manuscript: "The registered-office artefact: how address concentration and reverse causality invert effect estimates in firm-to-premises data linkage" (previously "One Address, 75,522 Companies: How the Registered Office Inverts Effect Estimates in Firm-Level Address Matching").

We thank the three referees. All three reproduced the sign reversal exactly, and the supervisor adjudication (ADJUDICATIONS.md, A13) confirmed both the finding and the corrections the referees demanded. The revision is substantial. We summarise the four structural changes first, then answer every MAJOR and MINOR point in turn. Section and table numbers below refer to the revised manuscript. Every empirical value in the revision was recomputed on the current pipeline and traces to RESULTS.md; nothing was carried over on trust.

## Summary of the main changes

1. Venue and framing. The paper is retargeted from Energy Economics to Data & Policy, and rewritten to lead with the general administrative-data method (an address join of a firm register to premises data can invert an effect estimate through registered-office concentration), with the EPC and insolvency application as the demonstration rather than the subject. This resolves R2 Major 1 and R3 Major 1, which both argued the paper faces away from an energy-economics audience.

2. Mechanism. The mechanism is rewritten around the corrected finding. The event rate by registered-office concentration is a non-monotone inverted U (Section 6, Table 6, Figure 5), and the inversion is driven by insolvency practitioners' offices, to which a failed company's registered office is migrated on the appointment of an office-holder, so address concentration is partly an outcome and the join induces reverse causality, not only selection. The former "well-rated A/B agent buildings full of high-insolvency shells" account is withdrawn (Section 6.3). This addresses R1 Major 1 and R3 Major 4.

3. Inference. Every model now carries cluster-robust standard errors at the premises and registered-address level (Sections 7.1, 7.3, 7.4). The naive model's headline significance is an iid artefact (band A moves from an iid p below 10^-70 to a premises-clustered p = 0.092) while the filtered model survives clustering (band F p = 3.4e-4), and an address-clustered standard error is added to the audit protocol (Box 1, item 4) as the cheapest diagnostic for the artefact. This addresses R1 Major 2, R2 Major 3, and R3 Major 2.

4. Sample selection, band G, and title. Missing SIC is now an explicit category rather than a listwise deletion, retaining all 1,332 primary events (Section 5.5); band G is reported in every band table and in the threshold path, and its instability is disclosed rather than attributed to a cured convergence artefact (Sections 7.3, 7.5); and the title no longer leads with the mega-agent count, which the corrected mechanism shows is the least relevant population. This addresses R1 Major 3, R1 Major 4, R1 Major 6, R3 Major 3, and R3 Major 5.

Two referee requests were acknowledged but not implemented as new computed results, and we say so explicitly rather than fabricate a number: a certificate-vintage-controlled robustness cut (R2 Major 2) and a Firth-penalised refit (R1 Minor 5, R3 Major 2). Both are flagged as stated limitations and future work in the manuscript; details below.

---

## Referee 1 (measurement econometrician). 6 MAJOR, 10 MINOR.

MAJOR 1 (mechanism misattributed; the inversion is insolvency-practitioner reverse causality, not well-rated agent buildings). Accepted in full and adopted as the paper's central result. Section 6 now reports the inverted-U event-rate curve (Table 6, Figure 5), identifies the 101-to-1,000 stratum as insolvency practitioners' offices carrying 66% of events (74.1% of all unfiltered events sit at IP-signature addresses), and states the reverse-causality channel: insolvency migrates the registered office to the practitioner's premises, so the address is insolvent by construction of the field. The IP-office decomposition is reported (Table 7): removing the three largest band A IP offices (26 Stroudley Road, Riverside House, 340 Deansgate) moves the naive band A odds ratio from 2.52 to 0.52 (M4x1); removing all 2,767 IP-signature addresses drops band A to 0.76 and dissolves the band F protection (M4x2). The institutional rule is added to Section 3.1 with citations to the change-of-registered-office mechanism (Companies Act 2006 s.87 [45]) and the Companies House liquidation-context process [46]. The A/B-building account is withdrawn (Section 6.3): the measured A/B tilt is 3.4 percentage points, far too weak to reverse a sign. The reframing to reverse causality is stated as the sharper, previously undocumented failure mode (Sections 1, 2, 9.1).

MAJOR 2 (nothing clustered; p < 10^-77 does not survive clustering; clustering is itself a missed diagnostic). Accepted in full. All models are refitted with premises-clustered (equivalently registered-address-clustered) standard errors; the clustered column is now the inference and the iid p is shown only for contrast (Tables 9, 10). M4 band A moves to premises-clustered p = 0.092 and no M4 band term retains significance (Section 7.4); M1 is essentially unaffected because the filtered sample averages about 1.5 firms per premises, and band F holds at clustered p = 3.4e-4 (Section 7.3). The claim that no standard error flags the artefact is corrected (Section 9.1), and the clustered standard error is added to the audit protocol as the cheapest available diagnostic (Box 1, item 4). We report that M1 surviving clustering is itself a result.

MAJOR 3 (outcome-informative sample construction: missing-SIC deletion removes 15% of events; IP addresses persist through the filter). Accepted in full. Missing SIC is now an explicit `SIC_MISSING` category, retaining the 1,424 firms and 201 events (199 in liquidation) the earlier draft deleted; the estimation sample equals the primary sample at 150,018 firms and 1,332 events (Section 5.5). The persistence of the reverse-causality channel through the concentration filter is reported: 244 primary-sample firms sit at IP-signature addresses carrying 191 events, and the M1x diagnostic that removes them (Table 12, final row) shows the endpoints hold (band A 0.462, band F 2.131) while band D loses significance (1.098, p = 0.25), so "monotone A through F" is now stated as an endpoint claim and the interior is attributed partly to the same practitioner channel (Sections 7.3, 7.6). As the referee noted, the M1x screen conditions on an outcome-derived address property and is therefore a diagnostic, not the recommended estimator; we say so and note the leave-self-out refinement.

MAJOR 4 (the separation-fix narrative is contradicted by the shipped results; band G is concealed by omission from the threshold table). Accepted in full. Band G is now reported in every band table (Tables 9, 12) and in the threshold path (Table 11) and Figure 4c. The Section 7.1 narrative is corrected: the convergence guard fixed silent non-convergence but did not and could not fix the band G path, which is a genuine, converged feature of the data; its swing (1.24 to 3.45 on the current specification, 0.83 to 3.32 at N <= 100 on the earlier specification) is disclosed rather than presented as a cured artefact (Section 7.5). Band G is explicitly excluded from the monotone-gradient claim.

MAJOR 5 ("monotone attenuation" is overstated and is enshrined as a diagnostic the paper's own path fails). Accepted. The threshold path is re-described accurately (Section 7.5): band A attenuates toward one through N <= 100, then jumps to 2.52 only when the deep-tail IP hubs enter without the filter; band F rises before attenuating; the inversion requires the hubs and is not a smooth monotone drift. Checklist item 6 (Box 1) is reworded to "attenuation of the filtered gradient as the threshold is relaxed, with instability concentrated where hub addresses enter." The Conclusion no longer claims monotone attenuation.

MAJOR 6 (the title and framing hang the inversion on an address that never enters a regression). Accepted. The title is changed to lead with the artefact, the mechanisms (concentration and reverse causality), and the inversion, and no longer leads with the 75,522 count. Section 6.2 states explicitly that 71 to 75 Shelton Street has zero T1 matches and enters no regression, that the mega-agent stratum has the lowest event rate (0.25%) and contributes 1.1% of events, and that the largest concentration in any estimation sample is 9,055 companies at a band D building. The count is retained in Section 5.2 as an emblem of the register's address pathology, with the explicit statement that it is not the source of the artefact.

MINOR 1 (off-by-one: shares with 51 others, not 52). Fixed. Section 5.6 now reads "shares its registered address with 51 other companies (a median of 52 companies at the address, including the firm)."

MINOR 2 (stale RESULTS.md multiplicity figures). Fixed. RESULTS.md was regenerated on the current run, and the manuscript now quotes the current multiplicity figures (mean 10.25 companies per matched premises, maximum 30,608, mean 1.77 premises per matched company, maximum 100) in Section 5.4.

MINOR 3 (primary event rate 0.888% versus M1 estimation-sample 0.761%; give both). Resolved by the Major 3 fix: because missing SIC is retained, the estimation sample equals the primary sample, so both rates are now 0.888% (1 in 113) and the discrepancy no longer exists. Stated in Sections 5.5 and 7.1.

MINOR 4 (Table 4 mixes denominators, 40.20% versus 40.92%). Fixed. Section 5.6 now footnotes that 40.20% is a share of the full 5,734,779-company register while the 40.92% of Appendix Table A2 is a share of the 5,633,517 keyed companies.

MINOR 5 (M2 band F interval is quasi-separated; consider Firth for the Gazette outcomes). Acknowledged, not computed. Section 7.7 now names a Firth-penalised refit [43] as the appropriate treatment for the quasi-separated Gazette F-band intervals. We did not add the Firth model as a computed result in this revision; the Gazette outcomes are reported as underpowered by construction (113 and 263 events after survivorship attrition) rather than as evidence on the gradient, so the fragile Wald interval is not load-bearing.

MINOR 6 (multi-premises tie-break rule appears only in a code comment). Fixed. Section 5.5 states the rule: a company matching more than one premises (131 of the 150,018 primary companies) keeps the premises with the larger floor area, and the choice is insensitive because it moves few firms.

MINOR 7 (Figure 4c truncates the no-filter band A point). Fixed in the figure: the y-axis is scaled to the data so the no-filter inversion point is not clipped (Figure 4 caption; produced by the pipeline).

MINOR 8 ("wrong floor in 81.9% of testable pairs" carries weight on "testable"). Addressed. The abstract no longer uses the "81.9% of testable pairs" phrasing. Section 5.3 retains the 81.88% figure but states it is conditional on both sides naming a floor and that only about 5% of addresses name a floor at all, so it is a lower bound on building-level mismatch within T2.

MINOR 9 ("bounded" is not Bailey et al.'s word). Fixed. The word "bounded" no longer appears in the characterisation of Bailey et al. [16]; Section 2 states 15% to 37% false links, systematically related to sample characteristics.

MINOR 10 (move the Gazette window A/B definition into the data section). Fixed. The window A (2023, all types) and window B (2022 to 2024, winding-up and administration) definitions are stated in Section 4.3.

---

## Referee 2 (energy economist). 5 MAJOR, 10 MINOR.

MAJOR 1 (reframe for the energy readership; stop generalising away from the application). Resolved by the venue decision, in the opposite direction to the referee's suggestion. The venue is now Data & Policy, whose remit is register-quality measurement and reusable methods, so the general administrative-data failure mode leads and the energy application is the demonstration. The referee's fallback advice ("as written the paper would be a strong submission to Data & Policy") is the course taken. The energy-directionality reframe the referee proposed is not adopted, because the supervisor adjudication (A13) found the A/B tilt it rests on (3.4 percentage points) too weak to carry the directional claim.

MAJOR 2 (the band is treated as time-invariant; no certificate-vintage control). Acknowledged as a stated limitation, not implemented as a new computed result. Section 3.2 now states that the asset rating is not strictly comparable across lodgement years because the modelling methodology moved under successive Building Regulations revisions; Section 4.1 notes that UPRN coverage is vintage-dependent so address-keyed premises skew old; and Section 7.6 gives the vintage reading of the surviving F-band association explicitly. We did not add a lodgement-year-controlled model or a 2019-to-2026 restricted cut in this revision, because neither was part of the recomputed pipeline and the manuscript admits no number that is not computed. We flag both as the natural next robustness step. We note, as the referee did, that this does not threaten the central artefact demonstration, which is a controlled M1-versus-M4 comparison under an identical specification.

MAJOR 3 (inference and unit of analysis: no clustering; multi-premises rule unstated). Accepted in full. All models are premises-clustered (Sections 7.1, 7.3, 7.4), and the multi-premises resolution rule (retain the larger-floor-area premises; 131 affected companies) is stated in Section 5.5.

MAJOR 4 ("owner-occupied" is the wrong word; tenure is unobserved). Accepted. The estimand is described throughout as firms registered at their own trading premises, or owner-operated; "owner-occupied" is removed. Section 5.6 states explicitly that the join establishes coincidence of registered office and trading premises but not ownership, that the dominant sectors are heavily leasehold, and that for leased premises the band partly reflects the landlord's investment behaviour, which bears on what the F-band association can mean.

MAJOR 5 (the mechanism does not explain "every feature" of M4; the M6 null needs confronting). Accepted. The "explains every feature" sentence is removed (the mechanism is now the reverse-causality account of Section 6, which does not claim to explain band G, and band G is explicitly reported as erratic). Section 7.6 now confronts the M6 null: the efficiency gradient does not steepen with sectoral energy intensity, which points away from an energy-operating-cost channel and toward band F as a proxy for building quality, location, landlord type, or vintage. The Guin et al. [6] parallel in Section 2 is adjusted to note their arrears result is itself consistent with non-energy quality channels.

MINOR 1 (MEES additions). Adopted in part. Section 8.3 now notes that the PRS Exemptions Register records lawfully exempted F and G lettings and is a partial discriminator between compliance and non-lodgement, that a letting can proceed on an existing valid certificate so lodgements are a flow rather than a census, and that the 2018 step is large relative to the secular pre-policy decline (24.00% in 2012 to 10.41% in 2017).

MINOR 2 (asset rating versus operational performance; say "modelled"). Fixed. Section 3.2 states the asset rating is a standardised-occupancy modelled measure rather than measured consumption.

MINOR 3 (assessment heterogeneity, SBEM versus dynamic simulation). Partially addressed. Section 3.2 notes the methodology has moved under successive Building Regulations revisions; we did not add a separate treatment of assessment-level heterogeneity (SBEM versus dynamic simulation model), which the register's fields would support but which was not part of this revision's computed outputs.

MINOR 4 (UPRN coverage is vintage-dependent). Fixed. Section 4.1 states this and links it to the comparability limitation.

MINOR 5 (SIC placeholder finding is a strength). No change requested; retained in Section 5.6.

MINOR 6 (Gazette nulls handled honestly). No change requested; retained in Section 7.7.

MINOR 7 (VOA clerical scoring would convert bounds into rates). Encouraged but not required by the referee, and not done in this build. Section 9.3 identifies the VOA non-domestic rating list as the highest-value fix and states that a scored precision rate is not yet claimed; a clerically scored sample against the VOA list is named as the route to convert the paper's lower bounds into rates. This remains a documented blocker rather than a completed step.

MINOR 8 (footnote reconciling 1,332 primary and the estimation events). Resolved by the Major 3 fix: the estimation sample now equals the primary sample (1,332 events), so no reconciliation is needed; the point is stated in Section 5.5.

MINOR 9 (Figure 4c is the best exhibit; advertise it). Addressed. The abstract and Section 1 foreground the threshold path and the clustering diagnostic, and the visual abstract has been regenerated to carry the clustered-inference message (see below).

MINOR 10 (A+ definition). Fixed. Section 3.2 defines A+ as an asset rating of zero or below.

---

## Referee 3 (editor's-eye). 5 MAJOR, 10 MINOR.

MAJOR 1 (venue and framing; desk-reject driver). Resolved. The paper is submitted to Data & Policy, the referee's identified natural home, and is reframed accordingly: the abstract and Section 1 lead with the general method, Section 8 is retitled "What this join can and cannot identify," and each not-identified subsection is stated as a finding about the data-generating institutions. JBES is dropped from consideration per the referee's advice.

MAJOR 2 (no clustering anywhere; report a Firth variant). Clustering accepted in full (see R1 Major 2). The Firth-penalised variant of M1 is acknowledged but not computed in this revision; the events-per-parameter concern is noted, and Firth is named as the appropriate treatment for the quasi-separated Gazette intervals (Section 7.7). We did not add a Firth model as a computed result, and we do not report one we did not run.

MAJOR 3 (differential loss of events; selection on the outcome inside a paper about selection). Accepted in full (see R1 Major 3). Missing SIC is retained as an explicit category; all 1,332 events are kept; the differential (dropped-firm event rate 14.1%, 199 of 201 dropped events in liquidation) is reported in Section 5.5 as the reason the earlier deletion was selection on the outcome.

MAJOR 4 (the mechanism is asserted, never directly shown). Accepted, and this is the core of the revision. Section 6 shows the mechanism directly: the event rate by concentration bin (Table 6, Figure 5), the A/B-band share by bin (Table 6, refuting the A/B-tilt story), and the IP-signature decomposition (Tables 6, 7). The three cross-tabs the referee asked for are now the paper's headline exhibit.

MAJOR 5 (citability engineering). Adopted in part. The checklist is now a numbered, named protocol (Box 1, "the concentration audit"); the size-biased diagnostic is a display equation (Section 5.2); the monthly snapshot archive is claimed in the first person with a commitment to publish the accumulating panel (Section 8.1); and the Data and code availability statement commits to a versioned public archive with a citable DOI at submission (we do not mint or cite a DOI we do not yet have). The optional second-outcome demonstration (showing the inversion on dormancy or firm age) was not added in this revision; it is a reasonable future extension but was not part of the recomputed pipeline.

MINOR 1 (hedonic-literature overreach). Fixed. Section 1 now describes [3], [4], [5] as property-to-property in design and does not claim they rest on this join shape; they motivate the firm-level questions that require the join.

MINOR 2 (reconcile 75,522 at first use). Fixed. Section 5.2 reconciles the string-level 75,522, the second normalised variant (11,849 further companies), the postcode-level 88,424, and press figures above 85,000 at first use.

MINOR 3 (conclusion overstates monotone attenuation). Fixed (see R1 Major 5). The Conclusion describes the point-estimate inversion and the threshold jump, not smooth monotone attenuation.

MINOR 4 (multi-premises resolution rule unstated). Fixed. Section 5.5 states the larger-floor-area rule and the 131 affected companies.

MINOR 5 (M4b uses admin SIC codes only; add an accounts-category variant). Acknowledged, not added. M4b excludes dormant and non-trading firms by administrative SIC code (Table 12); an accounts-category-based dormant exclusion (the 7.16% filing dormant accounts) was not run as a separate model in this revision. Since M4b already changes nothing (band F 2.031), the robustness point stands; the additional variant is noted as available.

MINOR 6 (abstract over length). Fixed. The abstract is 232 words, within the 250-word limit, with the corrected mechanism and the clustering result stated once each.

MINOR 7 (highlights do not mention the checklist). Resolved by restructuring for the venue: the Elsevier-style highlights are replaced by a Data & Policy impact statement, and the audit protocol (Box 1) and the clustering diagnostic are stated in the abstract and Section 9.

MINOR 8 (Figure 2 is the weakest exhibit; the visual abstract could be a figure). Figure 2 is retained in the estimand section (Section 5.6) because the manuscript's figure embeds are preserved for this revision; the visual abstract is regenerated (below). We did not demote Figure 2 to the appendix, to keep all five pipeline figures embedded; we can move it at typesetting if the editor prefers.

MINOR 9 (retitle Section 6 / "What is not identified"). Fixed. The section is now Section 8, "What this join can and cannot identify," and each subsection leads with the constructive point (the forward-accumulated panel, the Gazette back-pull, the descriptive MEES break) before the negative one.

MINOR 10 (proof-stage reference item, [17] singular/plural). Noted for proof. Reference [17] is retained as verified; the Crossref metadata title uses the singular "Response Error" while the manuscript follows the published plural, a discrepancy logged in verified.csv for resolution at proof.

---

## Visual abstract

The visual abstract is regenerated from the processed outputs (`data/processed/03_analysis_stats.json`), reading all values programmatically. The point estimates are unchanged (naive band A 2.52, band F 0.64; filtered band A 0.47, band F 2.03), but the error bars are now the premises-clustered 95% intervals rather than the iid intervals, so the naive panel's intervals cross one (the inversion is not significant, band A clustered p = 0.09) while the filtered panel's intervals for bands A and F do not. The title and footnote state the corrected message: the gradient inverts in point estimate but not once inference clusters by address, and the filtered gradient survives. This removes the earlier visual assertion of "enormous precision" for the naive model, which the revision retracts.

## References changed

Two references were added, both verified and logged to `references/verified.csv`: [45] Companies Act 2006 s.87 (change of address of registered office; the legal mechanism by which an office-holder migrates a company's registered office), and [46] Companies House guidance on changing the registered office of a company in liquidation (the liquidation-context process). Both anchor the insolvency-practitioner migration institution added to Section 3.1 at R1 Major 1's request. No existing reference was removed. The three nearest-neighbour citations ([27] Di Consiglio and Tuoto, [28] Crampton, Gilman and Mari, [29] ONS) are retained with their explicit deltas. The verified-true novelty framing (concentration as a linkage hazard, the size-biased exposure measure, the demonstrated sign reversal, and the validated screen, now sharpened by the reverse-causality channel) is retained and unchanged in substance.
