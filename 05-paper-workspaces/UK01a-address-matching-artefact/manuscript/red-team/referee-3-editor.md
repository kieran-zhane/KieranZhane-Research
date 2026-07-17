# Referee 3 report — editor's-eye review for Energy Economics

**Manuscript:** "One Address, 75,522 Companies: How the Registered Office Inverts Effect Estimates in Firm-Level Address Matching" (G3 working draft, 2026-07-16, ~9,100 words)
**Referee:** Referee 3, acting with a handling editor's eye (desk screening + citability)
**Date:** 2026-07-17
**Materials consulted:** MANUSCRIPT.md (full), RESULTS.md, references/VERIFICATION-REPORT.md, all four figures, visual_abstract.png. Independent novelty checks re-run from scratch (Part B); the prior verification pass was *not* taken on trust.

---

## Part A. Desk screening at Energy Economics: would I send this out?

**No. As framed, I would return this without review, with a note that the paper is good and the venue is wrong.** I estimate desk-reject probability at EE across plausible handling editors at 55–65%; my own decision would be to desk-reject with a transfer suggestion. The triggers are concrete:

1. **The abstract's first two sentences are pure record-linkage methodology.** "Researchers increasingly join firm registers to premises-level data on address… We show that this join, executed naively, produces a clean, precisely estimated, and wrong-signed result." An EE editor screens for the energy-economics contribution in the first ten lines and does not find one until the EPC/insolvency numbers arrive mid-paragraph — and those are immediately disclaimed.
2. **Every energy result in the paper is either survivor-conditioned or declared unidentified.** The paper says so itself, admirably: "We deliberately do not claim the substantive result that survives the filter as a causal finding" (§1), and §6 states that survival, the energy-shock DiD, and MEES incidence are all "not identified with data that exists today." Honesty is a scientific virtue and an editorial liability at a field journal: what remains for the EE reader is a conditional association (band F OR 2.04) the authors refuse to interpret.
3. **There is no named victim inside EE's corpus.** §1 motivates with the hedonic literature [3–5], but those are property-to-property joins that this artefact cannot touch — the manuscript still says that literature "rests on joins of this shape," which is an overreach (see MINOR 1; the internal verification pass flagged this and the fix was not taken). The only executed firm-premises join in the wild, Crampton–Gilman–Mari [28], *avoided* the artefact by buying licensed occupier data. So the warning is prophylactic: it protects the next hundred studies, not the last hundred. Prophylactic warnings get published — but in methods-tolerant venues.

**Is a paper whose central result is a warning publishable at all?** Yes, emphatically — this objection would be wrong. The inversion *is* a positive finding: a measured artefact, with a mechanism, a size (2.62 vs 0.53 on the same coefficient), and a validated cheap fix. The relevant precedents are Bailey et al. (2020) on false links, the automated-linkage audit literature, and the shift-share critique papers: all "warning" papers, all heavily cited. But note where they landed: JEL, econometrics and methods venues, not field journals. The format is publishable; the venue is the problem.

**What would flip the desk decision at EE** (if the author insists): invert the framing. Lead with the energy question — "do firms at inefficient premises fail more often? The obvious open-data design answers this question upside down" — put the M1 gradient and its relation to Guin et al. [6] up front as the corporate counterpart of the green-mortgage result, and convert §6.1's snapshot-archiving point into an explicit data-policy recommendation for Companies House/DESNZ. Even then I put survival past the desk below 50%, and the referees EE would select (applied energy economists) are the wrong audience for the paper's real asset.

---

## Part B. Independent novelty verification

Instructed not to trust the prior verification pass (four sister papers shipped false novelty claims), I re-ran the thirty-second-editor checks and several deeper ones.

**Checks run and what they returned:**

1. **BoE SWP No. 1,187, Crampton, Gilman & Mari, "Staying afloat" (June 2026).** Exists; confirmed via the Bank's site and the Bank Underground summary (28 Nov 2024). The full PDF returns 403 to automated fetch, so I verified via the public summary: the data construction "integrate[s] firm-level corporate records, with Ordnance Survey business-premise address information and publicly available flood maps," with Experian for small-firm balances. That is occupier-based premises matching under a licensed product — consistent with the manuscript's characterisation in §1.1/§7.3 — and the summary contains no mention of registered offices, trading addresses, formation agents, or address concentration. The manuscript's more specific claims (Levenshtein against the AddressBase occupier field, EPC floor-area augmentation) rest on the verification pass's full-text extraction; they are consistent with everything publicly visible, but the author should re-confirm the exact wording against the PDF before submission, since the §1.1 delta paragraph leans on it. **Verdict: correctly cited, correctly distanced; not a scoop of this paper's claim.**
2. **ONS "Multiple business registrations at a single postcode" (2016, 2018–2023 releases).** All exist. Postcode-level, business-demography focus; "the formation agent can register thousands of businesses at a single address"; mitigation is ad hoc exclusion. No firm-level size-biased exposure measure, no join to premises data, no downstream estimate, no validated threshold. **Verdict: genuine antecedent for the phenomenon, correctly cited as [29], does not pre-empt.**
3. **The named "biggest risk": a government product joining Companies House to EPC.** I checked ND-NEED (DESNZ) directly: it is built from the Non-Domestic Rating list, Experian business data, meter-level consumption, and EPC/DEC records aggregated to UPRN building level. **Companies House appears nowhere in it.** The ONS Data Science Campus EPC work (SAP-score prediction, Address Index linkage) is property-side, UPRN-based, no firm register. **No UK government product joins CH to EPC. The manuscript's implicit claim survives.**
4. **Sign reversal in the linkage literature.** Searched the record-linkage/linkage-error literature for any demonstrated sign reversal from linkage error. The canonical results remain attenuation (Neter et al.; Scheuren–Winkler; Lahiri–Larsen); informative linkage error is a recognised concept (Di Consiglio–Tuoto, now [27]) but I found **no prior demonstration of a sign-reversing artefact from string-correct matches**, in that literature or elsewhere.
5. **Grey literature.** The headline *fact* is not new and is in active circulation with the same rhetorical shape: a December 2025 financial-crime blog is literally titled "One address and 85,000 companies: Welcome to Shelton Street"; The Data City sells a registered-vs-operating-address product; journalism has covered Shelton Street and 128 City Road for years; the US "super-node" registered-agent analyses exist in fintech grey literature. None of these measures concentration as a *linkage hazard*, none demonstrates a downstream estimate consequence, none validates a screen. But see the Title discussion (Part C) — the paper's hook is its least novel element.
6. **Substantive-side neighbour watch item.** University of Edinburgh project "Creditworthiness and energy efficiency: insights from Scottish SMEs" (Jiang, Yin, Yan; finished July 2025; no visible outputs yet). Scottish data (a separate EPC register, outside this paper's E&W scope). Not a scoop of the methods claim; monitor for outputs before submission, and consider a one-line scope note.

**My independent novelty verdict: the sharpened claim is genuine.** The *phenomenon* (formation-agent concentration) is well documented — by ONS since 2016, by journalists, by the fincrime literature — and the paper correctly cites this and claims no priority over it. The *sharpened* claim — measuring registered-office concentration as a linkage hazard with the size-biased firm-level exposure (81.36% vs 39.46%), demonstrating the sign reversal it produces in a downstream estimate, and validating a threshold screen with the full attenuation path — is, as far as my checks can establish, **first**. Unlike the four sister papers, this novelty statement is precisely worded, correctly hedged, names its three nearest neighbours with explicit deltas, and survives independent attack. This is the strongest novelty position in the programme.

---

## Part C. The title

"One Address, 75,522 Companies" is catchy and truthful, and the subtitle does carry the method. Three problems:

1. **The hook is the least novel fact in the paper.** The concentration number is exactly what ONS, journalists, and a December 2025 blog post ("One address and 85,000 companies") already headline. The novel content — hazard measurement, inversion, validated screen — lives entirely in the subtitle.
2. **The number invites "you're wrong" letters.** Press and building-level counts run 85,000+; the paper's 75,522 is a string-level count on one snapshot (postcode-level: 88,424). The reconciliation exists in §4.3 but arrives 15 pages after the title. A footnote at first use of 75,522 reconciling string, building, postcode, and press figures is mandatory.
3. **It reads as investigative journalism, not as the canonical methods reference.** Researchers citing a screening rule in a data appendix want a title that names the concept they are invoking.

Recommendation: name the artefact. E.g., "**The registered-office artefact: one address, 75,522 companies, and sign reversal in firm-premises address matching**." Keep the number — it is a good number — but make the citable concept the first noun phrase. (If the author keeps the current title, it will not sink the paper; this is optimisation, not repair.)

---

## Part D. Citability

A methods-warning paper lives on being *the thing people cite when justifying an address-matching decision*. The raw material for that is all here and none of it is packaged:

- **The checklist is a wall of prose.** §7.2's seven points are unnumbered, unboxed, unnamed, embedded in a paragraph. Required: a numbered, boxed protocol (Table or Box 1) with short imperative names ("1. Measure concentration before matching. 2. Distrust structured agent fields. …"), the decision rule stated as a formula, and a name the field can adopt (e.g., "the concentration audit"). Put the box in the paper's front half or as a one-page appendix that survives photocopying. The abstract's final sentence mentions the checklist; the highlights do not — fix.
- **The two-number diagnostic (81.36% / 39.46%) is the paper's most portable asset** and the text knows it ("the single most informative pair of numbers in this paper"). Give it a display equation box, not two inline formulas.
- **The snapshot archive is citability gold and is currently invisible.** §6.1 says "monthly capture began in July 2026" without saying *whose*. If the author is archiving monthly CH snapshots, say so in first person, commit to publishing the accumulated panel, and the paper becomes the mandatory citation for every future UK firm-survival study. If it is not the author's capture, the sentence is unsupported — clarify either way.
- **No repository URL or DOI.** For a paper whose credibility is "every number reproduces in six minutes," the Data and code availability section must name a public repository (Zenodo DOI) at submission. Currently it describes the pipeline without pointing to it.

---

## Part E. Fit and expected value

- **Energy Economics (author's primary):** wrong venue as framed; desk risk 55–65%; even past the desk, EE referees will demand the causal energy result the paper honestly refuses to supply. Expected value: low.
- **JBES (author's fallback 1):** a mistake. JBES wants methodological innovation — a new estimator, theory, or general procedure. This paper is a (superb) measurement case study with a validated screening rule; it contains no econometric innovation in JBES's sense. Desk risk higher than EE (~80%). Drop it from the list.
- **Data & Policy (author's fallback 2):** the natural home. Register-quality measurement, a reusable protocol, open pipeline, policy recommendation for register design (§7.3's "one field" point) — this is precisely D&P's remit, and the paper would be a strong accept there. Lower prestige, but the citation channel for a methods-warning paper (data appendices justifying matching decisions) does not care much about journal prestige; it cares about findability.
- **The ambitious play not on the author's list: JRSS Series A.** Applied statistics with policy resonance, comfortable with "the estimand is not identified" as a finding, strong survey/register-methods tradition. Higher prestige than D&P, real but tolerable risk. **Journal of Official Statistics** is the third methods option (register-based statistics is its core), slower and lower visibility.
- **If an energy venue is non-negotiable: Energy Policy, not Energy Economics.** The EPC data-quality literature the manuscript cites ([36] Hardy & Glew) lives at Energy Policy; a data-quality warning about EPC joins is squarely in its remit.

**Where the expected value lies: Data & Policy (probability-weighted), JRSS-A (prestige-weighted).** My advice: submit to Data & Policy, cite-optimise as in Part D, and let the checklist do the compounding.

---

## MAJOR points

**MAJOR 1 — Venue and framing (the desk-reject driver).** As detailed in Part A. Required if EE is retained: rewrite the abstract and §1 to lead with the energy question and the M1/Guin-et-al. connection; convert §6.1 into a data-policy recommendation; accept ~50%+ desk risk anyway. Recommended instead: retarget to Data & Policy (or JRSS-A), where the current framing is already correct.

**MAJOR 2 — Inference: no clustering, anywhere.** The design assigns the regressor at *premises* level and the paper's entire thesis is that firms cluster at shared addresses — yet every model is an unclustered IRLS logit. In the primary sample, 150,018 firms sit at 101,567 premises (mean 1.48/premises); in M4, 476,437 firms include a single premises hosting 30,610 companies sharing one certificate and one band. Within-address error correlation is not a technicality here; it is the paper's own mechanism, operating inside its standard errors. The headline $p = 4.5\times10^{-78}$ is computed under an independence assumption the paper spends eight pages demolishing — a referee will relish pointing this out. Required: recompute *all* models with cluster-robust standard errors at the registered-address (or premises) level, report cluster counts, and re-state headline p-values. M4 will remain overwhelming (the rhetorical point survives easily); M1's band-F CI (1.39–3.01 on 35 events) may widen materially, and the paper must show it. Additionally: with 1,131 events and ~130 parameters (bands + ~20 SIC + 105 postcode areas + 2 covariates), events-per-parameter is ~8.5, below the conventional 10; report a Firth-penalised variant of M1 as robustness — the paper cites Heinze–Schemper [43] and then does not use it.

**MAJOR 3 — Differential loss of events into the estimation sample: selection on the outcome, inside a paper about selection.** The manuscript's own tables expose it: Table 6's events sum to 1,332 on 150,018 firms; Table 7 estimates on 148,594 firms with 1,131 events. Requiring non-missing band, SIC, floor area, and age therefore drops 0.95% of firms but **15.1% of events** (201 of 1,332); the insolvency rate among dropped firms is ~14%, roughly eighteen times the retained rate. Firms in insolvency proceedings are far more likely to lack a usable covariate — most plausibly the SIC code. Silently absorbing this in a paper whose thesis is "characterise your selection or it will invert your estimates" is an irony no referee will pass up. Required: diagnose which covariate drives the loss; retain the firms via an explicit missing-SIC (or equivalent) category, exactly as the pipeline already does for rare levels; show M1 is stable. If the gradient moves, that is a finding, and the paper must report it.

**MAJOR 4 — The mechanism is asserted, never directly shown.** The causal chain — agent offices are large, modern, A/B-rated buildings hosting shells and dormant companies with high open-insolvency rates — is stated in §5.4 and §7.1 as narrative. The evidence in the paper is indirect (the inversion, the threshold path, Table 4's composition shifts). Three cheap cross-tabs close the loop and are absent: by companies-at-address bin (≤5, 6–25, 26–100, >100), report (i) the open-insolvency rate, (ii) the band composition of matched premises (share A/B), (iii) the dormant/shell/agent-administered share. If the story is right, all three gradients will be steep and the artefact's anatomy is demonstrated rather than trusted. This is one table. Required.

**MAJOR 5 — Citability engineering.** As detailed in Part D: boxed numbered checklist with a name; display-box the 81/39 diagnostic; clarify and claim the snapshot archive; add repository DOI. Optional but valuable within this point: demonstrate the artefact on a *second* outcome (e.g., dormancy or firm age) under the naive join, to show the inversion is a property of the join rather than of the insolvency variable — one paragraph, one appendix table, and it forecloses a whole referee objection class.

---

## MINOR points

1. **§1 overreach on the hedonic literature.** [3–5] are property-to-property joins; "rests on joins of this shape" is wrong for them and a referee who knows Fuerst–McAllister will say so. Add the flagged clause ("or property-to-property analogues of it") — the internal verification pass already required this and it was not applied.
2. **Reconcile 75,522 at first use.** Footnote: string-level 75,522; same building under a second string +11,849; postcode-level 88,424; press figures 85,000+ include historic/dissolved registrations. Pre-empts the "your number is wrong" letter.
3. **Conclusion overstates monotone attenuation.** "Attenuates monotonically as they do" is true for band F only; the band-A path in Table 9 is non-monotone (0.844, 0.906, 0.751, 0.790, then 2.62). Restrict the monotonicity claim to band F or describe band A's tail jump accurately.
4. **Multi-premises firms: resolution rule unstated.** Matched companies map to a mean 1.57 premises (max 72), yet the primary sample has ≈1 pair per company (150,149 pairs, 150,018 companies). Somewhere a premises-per-firm choice is being made; the manuscript never states the rule. State it (latest certificate? unique after filter?) and count the affected firms.
5. **M4b's "excluding dormant" uses admin SIC codes only** (99999/74990, dropping 2,030 firms), while 7.16% of the primary sample files dormant *accounts* (~10,700 firms). Add an accounts-category-based exclusion variant; if it also changes nothing, the robustness claim strengthens.
6. **Abstract: ~330 words, well over Elsevier norms, and reads as a results dump** (a dozen numbers, three findings, one estimand statement). Rewrite at ≤250 with one number per sentence at most. Keep the final checklist sentence.
7. **Highlights:** all within the 85-character limit (good); none mentions the checklist — swap one in.
8. **Figure 2 is the weakest exhibit** and its content is estimand-characterisation, not result; move to the appendix. Figures 1, 3, 4 are excellent and self-contained. The visual abstract is exactly right — the two-panel inversion is the paper in one image; consider reusing it as Figure 5 (graphical summary) if the venue permits.
9. **§6 title.** "What is not identified" is honest and correct for a methods venue; consider "What this join can and cannot identify" and lead each subsection with the constructive sentence (the forward-accumulation design, the Gazette back-pull) before the negative one. At EE this section as titled is a desk-reject accelerant; at D&P it is a selling point.
10. **Proof-stage items from the verification pass not yet closed:** ref [17] title singular/plural against the JSTOR scan. (Refs [18], [27]–[32] fixes verified as applied — the reference apparatus is in unusually good shape: 44 references, dense, current, and every high-risk citation checks out.)

---

## Summary judgement

This is the best-executed paper in the programme and the first whose novelty claim survives independent attack. The artefact is real, large, mechanically explained, and reproducible; the honesty about identification is a strength, not a weakness — *in the right venue*. The three genuine empirical vulnerabilities (unclustered inference, the 201 lost events, the asserted mechanism) are all fixable with the data in hand, and none threatens the central result. The venue choice is the only strategic error: Energy Economics will most likely bounce it, and JBES almost certainly will; Data & Policy or JRSS-A will publish it and the checklist will accumulate citations for a decade.

**Recommendation:** Major revision (MAJOR 2–5), then submit to **Data & Policy** (or JRSS-A as the prestige play; Energy Policy if an energy venue is required). Do not submit to JBES.

**Desk-reject at Energy Economics as framed: YES.**

**Counts: 5 MAJOR, 10 MINOR.**
