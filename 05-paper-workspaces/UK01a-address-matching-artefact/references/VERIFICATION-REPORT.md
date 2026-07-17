# UK01a — Independent Reference Verification & Nearest-Neighbour Report

Manuscript: "One Address, 75,522 Companies: How the Registered Office Inverts Effect Estimates in Firm-Level Address Matching" (G3 working draft, 2026-07-16)
Verifier: independent reference-verification agent (mandatory pre-G3 pass per PAPER-PROTOCOL.md, incl. the mandatory nearest-neighbour search).
Date: 2026-07-16. All checks re-run from scratch; the author's log was not trusted as evidence.

---

## PART 1 — NEAREST-NEIGHBOUR SEARCH (topic + data source, not title)

### Verdict on the novelty claim

The manuscript's precise novelty sentence (§1.1) — *"To our knowledge no prior study measures registered-office concentration as a linkage hazard, quantifies its effect on a downstream estimate, or validates a screening rule against it"* — **survives as worded**. No prior work was found that measures companies-per-registered-address as a matching hazard, demonstrates a sign-reversal in a downstream estimate, or validates a concentration filter.

**But the manuscript currently FAILS the G3 nearest-neighbour requirement on structure and coverage:**

1. The G3 gate requires the manuscript to **name the three closest existing works and state the delta explicitly in §2**. The manuscript names none — it has only the one-sentence "to our knowledge" claim in §1.1. This is exactly the pattern that burned UK-11.
2. Two close neighbours are **uncited**, and one of them is a June 2026 Bank of England working paper that a referee at Energy Economics is very likely to know.

The task's named "single biggest risk" — a UK government product quietly joining Companies House to EPC — was hunted specifically: **no such product exists.** DESNZ's ND-NEED (the dataset that killed UK-12's novelty claim) was checked in detail: it links VOA/NDR+SMV buildings to gas/electricity meters at UPRN level and attaches business *size* from **Experian** occupier data; it uses neither Companies House nor the EPC register, and its unit is the building, not the firm. UCL's 3DStock/London Building Stock Model links EPC↔VOA↔OS premises-side only (no firm register). ONS's IDBR-based products link VOA to *statistical* local units precisely because the IDBR carries trading locations from VAT/PAYE — which corroborates, rather than undermines, this paper's thesis about the CH registered office.

### The three closest works (and the delta)

**NN1 — Crampton, B., Gilman, R.-H., and Mari, R. (2026). "Staying afloat: the impact of flooding on UK firms." Bank of England Staff Working Paper (June 2026); Bank Underground post 28 Nov 2024.**
https://www.bankofengland.co.uk/working-paper/2026/staying-afloat-the-impact-of-flooding-on-uk-firms
The closest existing execution of the paper's target join-shape, published the month before this draft: Companies House register records (via Bureau van Dijk FAME) + Experian, matched to business-premises addresses (Ordnance Survey AddressBase Premium, UPRN), **augmented with EPC data via UPRN** (floor areas), then joined to flood maps — firm outcomes including termination estimated on the result. I extracted the full text and checked: the phrases "registered office", "trading address", and "formation agent" occur **zero** times; there is no concentration measurement and no agent filter. Critically, their matching is **not** the naive address join this paper attacks: they block on postcode and match **firm name (Levenshtein) against AddressBase's occupier-organisation field**, under a licensed PSGA product — i.e., they bought their way past the artefact with exactly the occupancy-based address source this manuscript's §7.3 recommends as "the highest-value fix", apparently without diagnosing the hazard they thereby avoided. **Delta:** UK01a measures the hazard, quantifies the sign-reversal a naive open-data join produces, and validates a cheap filter that needs no licensed data. **Required:** cite this paper in §1.1/§7.3 and state that delta explicitly; a BoE-adjacent referee will otherwise produce it as a counterexample to "no prior study".

**NN2 — Office for National Statistics. "Multiple business registrations at a single postcode" (methodology notes 2018, 2019; article 2023).**
https://www.ons.gov.uk/businessindustryandtrade/business/activitysizeandlocation/articles/multiplebusinessregistrationsatasinglepostcodeuk/2023
Official statistics has documented since 2018 that "the formation agent can register thousands of businesses at a single address" and that this distorts sub-national business demography (birth/death spikes, artificial survival rates, e.g. 3,480 business deaths in Bromsgrove in one year; affected postcodes tabulated by local authority). ONS's mitigation is ad hoc exclusion of known cases plus user warnings. **Delta:** ONS documents the phenomenon at postcode/count level for *demography statistics*; it has no firm-level size-biased exposure measure (the 81.36%-vs-39.46% asymmetry), no analysis of what concentration does to an address-*join*, no downstream estimate, and no validated threshold rule. **Required:** cite it — an uncited official-statistics antecedent for the paper's core phenomenon is a UK-2-Littlechild-shaped hole. (US analogue in grey literature: registered-agent "super-node" addresses concentrating ~26.6% of registrations at 0.21% of addresses — Enigma/Nexus analyses; optional citation.)

**NN3 — The informative-linkage-error literature: Di Consiglio, L., and Tuoto, T. (2018). "When adjusting for the bias due to linkage errors: A sensitivity analysis." Statistical Journal of the IAOS 34(4), 589-597, https://doi.org/10.3233/SJI-170377; with Harron et al. (2014) [already ref 23] and Bailey et al. (2020) [already ref 16].**
The manuscript's contrast — classical mismatch noise attenuates; this artefact is directional and sign-reversing — is **correct as far as the canonical results go** (Neter et al. 1965; Scheuren-Winkler 1993; Lahiri-Larsen 2005 all treat mismatch as attenuating/noise-like, and no sign-reversal result was found in that tradition, including the modern mixture-model strand, JRSS-A 2025). But *non-random, informative* linkage error — error correlated with unit characteristics and outcomes — is a recognised concept in that literature (Di Consiglio-Tuoto; Harron; Bailey's "systematically related to baseline sample characteristics"). **Delta:** what is genuinely new here is the mechanism (string-*correct* matches whose economic meaning is wrong; a hub-address subpopulation concentrated at one stratum of the regressor) and its measured, sign-reversing consequence. **Advisory:** soften §1.1's "a mechanism that the existing framework does not cover" to engage informative linkage error explicitly, then state the sharper claim. As currently worded it is one referee-sentence away from looking unexamined.

Also checked and genuinely distinct (no action needed beyond optional mention): ND-NEED (Experian-to-building, no CH, no EPC); 3DStock/LBSM (premises-side only); The Data City (commercial registered-vs-operating address product, no hazard measurement); Aligned Assets/commercial CH-to-AddressBase products (consistent with the manuscript's "no *open* UPRN-to-company crosswalk" claim, which remains accurate); shell-company-detection literature (uses shared addresses as fraud features, not as a linkage hazard); Bin Chi's PPD-EPC linkage (property-to-property, domestic).

---

## PART 2 — PER-REFERENCE VERIFICATION (40/40 re-verified)

Method: every DOI resolved independently via Crossref (bibliographic fields compared programmatically); every non-DOI URL fetched live 2026-07-16; claim-support checked against the marker's sentence; special-attention items per task. Citation mechanics checked programmatically: all 40 entries used, first appearances in strict order [1]→[40], no dangling or unused entries — **clean**.

| Ref | Citation (short) | Existence/accuracy | Claim-support | Verdict |
|---|---|---|---|---|
| 1 | Einav & Levin 2014, Science 346(6210) 1243089 | Crossref confirms | supports §1 | OK |
| 2 | Jarmin 2019, JEP 33(1) 165-184 | Crossref confirms | supports §1 | OK |
| 3 | Eichholtz/Kok/Quigley 2010, AER 100(5) 2492-2509 | Crossref confirms | supports §1 | OK |
| 4 | Fuerst & McAllister 2011, REE 39(1) 45-69 | Crossref confirms | supports §1 | OK |
| 5 | Fuerst et al. 2015, Energy Econ 48 145-156 | Crossref confirms | supports §1 | OK |
| 6 | Guin/Korhonen/Moktan 2022, Econ Letters 213 110320 | Crossref confirms (published version per ADJUDICATIONS A1) | abstract verified verbatim: arrears result robust to borrower income and LTV — exactly as claimed in §1.1 | OK |
| 7 | Allcott & Greenstone 2012, JEP 26(1) 3-28 | Crossref confirms | supports §1 | OK |
| 8 | Sharman 2010, JEP 24(4) 127-140 | Crossref confirms | supports §1 agent-industry claim | OK |
| 9 | Findley/Nielson/Sharman 2014, CUP | Crossref confirms book DOI | supports §1 | OK |
| 10 | Newcombe et al. 1959, Science 130(3381) 954-959 | Crossref confirms | supports §1.1 | OK |
| 11 | Fellegi & Sunter 1969, JASA 64(328) 1183-1210 | Crossref confirms | supports §1.1 | OK |
| 12 | Jaro 1989, JASA 84(406) 414-420 | Crossref confirms | supports §1.1 | OK |
| 13 | Christen 2012, Springer | Crossref confirms | supports §1.1 | OK |
| 14 | Herzog/Scheuren/Winkler 2007, Springer | Crossref confirms | supports §1.1 | OK |
| 15 | Abramitzky et al. 2021, JEL 59(3) 865-918 | Crossref confirms | supports §1.1 | OK |
| 16 | Bailey et al. 2020, JEL 58(4) 997-1044 | Crossref confirms | AEA abstract verified: "15 to 37 percent of links… are classified as errors"; "false links are systematically related to baseline sample characteristics"; attenuation up to 29% — supports §1.1 and §7.1 exactly | OK |
| 17 | Neter/Maynes/Ramanathan 1965, JASA 60(312) 1005-1027 | Crossref confirms (note: Crossref/JSTOR metadata titles it "…Response Error" singular; manuscript has plural — check at proof) | supports "mismatches bias regression even at low rates"; attenuation attribution is the standard reading (slope bias toward zero) | OK (cosmetic note) |
| 18 | Scheuren & Winkler 1993, Survey Methodology 19 | **MISMATCH — pages are 39-58, not 35-58.** Independent evidence: (a) the digitised original (StatCan 12-001-X199300114476, /1993001/article/14476-eng.pdf) is exactly 20 pages = 39-58 inclusive; (b) Thibaudeau, same issue, occupies pp. 31-38, which is arithmetically incompatible with a start at 35; (c) Winkler's own Census Bureau reference lists give 39-58. The author's "correction" to 35-58 reproduced a typo that circulates in later StatCan reference lists (e.g. the 2005 12-001-X issue). | supports the attenuation/correction claim | **MISMATCH → fix pages to 19(1), 39-58; recommend citing the StatCan article PDF URL as the stable link** |
| 19 | Lahiri & Larsen 2005, JASA 100(469) 222-230 | Crossref confirms | supports §1.1 | OK |
| 20 | Ridder & Moffitt 2007, Handbook of Econometrics 6B ch.75 5469-5547 | Crossref confirms | supports §1.1 | OK |
| 21 | Harron et al. 2017, Big Data & Society 4(2) | Crossref confirms | supports §1.1 | OK |
| 22 | Bohensky et al. 2010, BMC HSR 10:346 | Crossref confirms | supports §1.1 (systematic bias from incomplete linkage) | OK |
| 23 | Harron et al. 2014, BMC Med Res Meth 14:36 | Crossref confirms | supports §1.1 (bias from false matches) | OK |
| 24 | Comber & Arribas-Bel 2019, Trans. in GIS 23(2) 334-348 | Crossref confirms | supports "address matching is among the hardest linkage problems" | OK |
| 25 | Heckman 1979, Econometrica 47(1) 153-161 | Crossref confirms | supports selection-as-specification framing | OK |
| 26 | Brown et al. 1992, RFS 5(4) 553-580 | Crossref confirms | supports survivorship framing | OK |
| 27 | Companies Act 2006 s.86 | legislation.gov.uk live; note s.86 is now the ECCTA-substituted text (in force 4 Mar 2024) | supports the duty; the no-trading-requirement point is correct under both wordings | OK (advisory: "s.86, as substituted" would be exact) |
| 28 | ECCTA 2023 c.56 | legislation.gov.uk live; s.28 "Registered office: appropriate address" confirmed; commencement 4 March 2024 confirmed via s.86 annotations (SI 2024/269) | "appropriate address… in force from March 2024" — supported by the Act. "an agent's address satisfies the new test" — true, but that proposition comes from Companies House guidance, not from the Act's text | **CLAIM-GAP (minor) → add Companies House registered-office guidance as a second citation for the agent-address-satisfies point** |
| 29 | Companies House Free Company Data Product | Page fetched; quote verified **verbatim**: "The Free Company Data Product is a downloadable data snapshot containing basic company data of live companies on the register." | supports the live-companies-only claims in §2.1/§6.1 | OK |
| 30 | SI 2012/3118 | legislation.gov.uk live; regs 6/7/7A require EPC on sale, letting, construction | supports §2.2 | OK |
| 31 | EPC bulk register (MHCLG) | Service fetched live; MHCLG-published; non-domestic certificates included | dataset citation | OK |
| 32 | Hardy & Glew 2019, Energy Policy 129 1168-1178 | Crossref confirms | supports EPC internal-error claim | OK |
| 33 | Crawley et al. 2019, Energies 12(18) 3523 | Crossref confirms | supports EPC measurement-error claim | OK |
| 34 | The Gazette insolvency notices | Fetched live; "Official Public Record", HMSO/TSO; notice types listed | dataset citation | OK |
| 35 | SI 2015/962 (MEES) | legislation.gov.uk live; reg 27(2): no new letting of sub-standard non-domestic property from 1 Apr 2018; no continuing to let from 1 Apr 2023; band E floor | supports §2.4 and §6.3 dates exactly | OK |
| 36 | Ferentinos/Gibberd/Guin 2023, Energy Econ 120 106555 | Crossref confirms | supports "MEES moved residential prices" | OK |
| 37 | ONS energy intensity (Environmental Accounts) | Fetched live; released 5 June 2026; OGL v3; intensity by SIC | dataset citation; author aggregates ~130 groups to 20 sections (consistent with manuscript wording) | OK |
| 38 | Albert & Anderson 1984, Biometrika 71(1) 1-10 | Crossref confirms | supports separation claim | OK |
| 39 | Heinze & Schemper 2002, Stat Med 21(16) 2409-2419 | Crossref confirms | supports penalised-likelihood claim | OK |
| 40 | King & Zeng 2001, Political Analysis 9(2) 137-163 | Crossref confirms | supports rare-events caveat | OK |

**Upgrade check:** no website citation has an unexploited peer-reviewed equivalent; [29][31][34][37] are dataset/regulatory citations, which the protocol reserves for exactly this use. No upgrades required. ([18] gains a stable StatCan article URL as part of its fix.)

**Counts: OK 38 · MISMATCH 1 (ref 18) · CLAIM-GAP 1, minor (ref 28) · UPGRADE-PROPOSED 0.**

---

## G3 VERDICT: **FIXES REQUIRED**

The reference list itself is in excellent shape (one wrong page range, one minor institutional-claim gap, zero mechanical faults). What blocks G3 is the nearest-neighbour requirement.

### Required fixes

1. **Add the mandatory nearest-neighbour statement naming the three closest works and their deltas** (protocol places it in §2; §1.1 is the natural home given this manuscript's structure — either satisfies the intent, but it must name the works):
   - Crampton, Gilman & Mari (2026, BoE SWP) — same join-shape (CH/FAME firms → AddressBase/UPRN premises, EPC-augmented), executed via licensed occupier-name matching; no concentration measurement, no bias quantification, no open-data screening rule. Also cite it in §7.3, where their design is literally the "highest-value fix" the section recommends.
   - ONS "Multiple business registrations at a single postcode" (2018-2023) — official quantitative documentation of formation-agent address concentration and its distortion of sub-national statistics; no size-biased firm-level measure, no join hazard, no validated threshold.
   - Informative-linkage-error literature (add Di Consiglio & Tuoto 2018, DOI 10.3233/SJI-170377, alongside existing refs 16/23) — and soften "a mechanism that the existing framework does not cover" to acknowledge informative linkage error before stating the sharper, true claim (string-correct hub-address matches; sign reversal; measured filter).
2. **Ref [18]: correct pages to 39-58** (Survey Methodology 19(1)); update verified.csv note; recommend adding https://www150.statcan.gc.ca/n1/pub/12-001-x/1993001/article/14476-eng.pdf as the stable URL.
3. **Ref [28]: add Companies House registered-office-address guidance** (GOV.UK) as the citation for "an agent's address satisfies the new test"; keep the Act for the appropriate-address duty and commencement.

### Advisory (non-blocking)

- [17] Crossref/JSTOR metadata gives "…Measurement of Response Error" (singular); manuscript has plural. Confirm against the JSTOR scan at proof stage.
- [27] cite as "s.86 (as substituted by ECCTA 2023 s.28)" for exactness.
- §1's claim that the hedonic literature [3-5] "rests on joins of this shape" mildly overstates: those are property-to-property joins. One clause ("or property-to-property analogues of it") would immunise it.
