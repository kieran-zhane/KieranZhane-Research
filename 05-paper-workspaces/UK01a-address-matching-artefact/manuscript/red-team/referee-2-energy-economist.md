# Referee Report — Referee 2 (Energy Economist)

**Journal:** Energy Economics (Elsevier)
**Manuscript:** "One Address, 75,522 Companies: How the Registered Office Inverts Effect Estimates in Firm-Level Address Matching" (G3 working draft, 2026-07-16)
**Referee expertise:** buildings, firm-level energy performance, EPC data
**Date:** 2026-07-17

---

## Summary of the paper

The paper joins the universe of non-domestic EPCs for England and Wales (1,302,387 certificates; 985,276 premises) to the full Companies House register (5,734,779 companies) on exact normalised address and shows that a regression of open insolvency on the premises' asset-rating band, run on the naive join, produces a precisely estimated, wrong-signed gradient (band A OR 2.62 vs C, p < 1e-77; band F 0.63). Restricting to registered addresses hosting at most five companies restores a monotone gradient (A 0.53 to F 2.04). The mechanism is the registered office: matching selects for formation-agent addresses (median address-sharing of a matched firm: 52 companies, vs 2 register-wide), which are large, well-rated office buildings hosting shells and dormant companies with high open-insolvency rates. The paper also documents that the register's care-of field is useless as an agent flag, that a postcode-plus-number tier places 81.9% of testable pairs on the wrong floor, that survival designs are unidentified because the register contains no dissolved companies, and that the MEES F/G letting break is visible but not attributable.

## Overall assessment

This is a careful, unusually honest piece of empirical work. The pipeline discipline (versioned normalisation rules, convergence assertion, hand-audit samples, machine-readable outputs) is exemplary, and the central demonstration — the same specification with and without the concentration filter, plus the monotone attenuation path in Table 9 — is convincing. The engagement with Crampton, Gilman and Mari [28] is well judged: the paper correctly identifies their AddressBase occupier-name match as the licensed route around the artefact, and positions its open-data screening rule as the alternative for researchers who cannot license that field. The reference apparatus is in good order.

My reservations are about (i) whether the paper, as currently framed, is addressed to this journal's readers; (ii) EPC-specific measurement issues the paper does not engage, which bear directly on the surviving association it reports; and (iii) two places where the paper's own claims outrun its evidence (the "owner-occupied" estimand label and the assertion that the mechanism explains "every feature" of the naive model).

## Does this belong in Energy Economics?

My verdict: **conditionally yes, but the current framing argues against itself, and the revision must fix that.**

The honest tension: the finding is a record-linkage artefact; EPC is the demonstration. Section 7.1 opens with the sentence: "The registered-office artefact is not an energy result and not a UK curiosity." A paper that tells Energy Economics readers, in its implications section, that its contribution is not an energy result has drafted its own transfer letter to Data & Policy or JBES.

The reason I nevertheless think the paper can earn its place here is a point the manuscript makes but underplays: **the contamination is not energy-neutral — it is loaded onto the energy variable itself.** Agent offices are large, modern, A/B-rated buildings; the erroneous subpopulation therefore lands at one end of the efficiency distribution, which is exactly why the bias is sign-reversing rather than attenuating. A researcher joining the same register to flood maps or broadband coverage inherits the same hub-address structure, but the direction and severity of the bias depend on where agent premises sit in the regressor's distribution, and for energy performance they sit at the extreme. This is a lesson specifically about EPC data in firm-level research, and the population most at risk is precisely this journal's readership: the green-premium literature ([3]-[5]) moving from hedonics to firm outcomes, the energy-efficiency-and-credit-risk strand ([6], and its corporate extensions), MEES evaluation, retrofit targeting, and the climate-financial-risk work in central banks and supervisors that attaches EPC ratings to corporate loan books. The Crampton, Gilman and Mari SWP — the target join executed at the Bank of England a month before this draft — settles the question of whether the design is live. It is.

So: the paper belongs here **if and only if** it is rewritten to face this audience. Concretely (see Major 1), the generalisation in Section 7.1 should come second, not first; the energy-specific directionality of the artefact should be a named result, not a by-product; and the surviving association needs the economic discussion an energy audience will expect (see Major 5).

If the authors are unwilling to reframe, my honest advice is that the paper as written would be a strong submission to Data & Policy, and the editor should not stretch scope for it.

---

## MAJOR comments

### Major 1. Reframe for the energy readership; stop generalising away from your own application.

Three required changes.

(a) Section 7.1's opening — "The registered-office artefact is not an energy result and not a UK curiosity" — must be recast. The correct claim, which the paper's own Tables 4 and 8 establish, is: the artefact is general in structure but energy-specific in direction, because agent premises are concentrated at the efficient end of the EPC distribution. State this as a result. A short calculation would make it concrete: report the band distribution of premises at addresses hosting >5 companies against the filtered sample (the machinery for this exists; Figure 2's data is adjacent to it). If, as the mechanism claims, agent-hosted matches are predominantly A/B premises, show the number.

(b) Section 1's claim that the literature pricing efficiency into rents, transactions, and mortgage performance [3-6] "rests on joins of this shape" overstates. Eichholtz-Kok-Quigley, Fuerst-McAllister, and Fuerst et al. are property-to-property designs; no firm register is involved. Guin et al. [6] is loan-to-property. One clause ("or on property-to-property analogues of it") fixes this; as written it invites the objection that the paper's motivating literature would not, in fact, be corrupted by the artefact.

(c) Add a short paragraph connecting the warning to the applications this journal's readers actually run: firm-level green-premium and energy-cost-pass-through designs, MEES compliance and incidence evaluation, retrofit-targeting analytics, and supervisory climate-risk exercises that attach EPC bands to SME exposures via company identifiers. The Crampton et al. discussion in 7.3 is the right anchor; the applications paragraph belongs beside it.

### Major 2. The asset-rating band is treated as a time-invariant premises attribute. It is not, and no certificate-vintage control appears anywhere.

The premises snapshot takes the latest certificate per premises, lodged anywhere in 2012-2026, and M1 regresses a 2026 outcome on that band with controls for SIC, log floor area, age, and postcode area (Section 5.1). Nothing conditions on when the certificate was lodged. This matters for three EPC-specific reasons:

(a) **The rating methodology moved under the series.** Non-domestic asset ratings are produced by SBEM (or approved dynamic simulation) under successive Part L revisions, and the 2022 update to carbon emission factors materially improved the modelled rating of electrically serviced buildings. A band C lodged in 2013 and a band C lodged in 2024 are not the same object. The paper cites EPC error literature [36,37] but never engages comparability across lodgement years.

(b) **MEES itself changed the composition of F/G certificates after April 2018** — the paper's own Table A4 shows F/G letting certificates collapsing to near zero. Post-2018, an F or G certificate in the matched sample is increasingly likely to be an old lodgement or a non-letting transaction. The band F firms driving the headline OR of 2.04 are therefore disproportionately firms at premises with stale certificates or outside the letting market, which is a distinctive population, and the interaction between the regulatory regime and certificate vintage is currently invisible in the specification.

(c) **Exposure timing.** A firm's 2026 insolvency status is being related to a rating measured up to 14 years earlier, with the lag varying systematically by band (given (b)).

Required: add certificate lodgement-year (or certificate-age) controls to M1/M4 and report a robustness cut restricted to certificates lodged in, say, 2019-2026. If the gradient survives, the paper is stronger; if it moves, the reader needs to know. Also state, in Section 3.1, that band is not strictly comparable across lodgement years and why. Note this does not threaten the central artefact demonstration (M1 vs M4 is a controlled comparison under an identical specification); it threatens the interpretation of the surviving association, which the abstract and Section 5.3 do put weight on.

Relatedly: the hybrid premises key (UPRN where present, address otherwise) can split a single building into two premises when its early certificate lacks a UPRN and a later one carries it, since UPRN coverage is strongly vintage-dependent. Quantify or bound this (e.g., how many address-keyed premises share a postcode and normalised address with a UPRN-keyed premises?), and note that the register's own back-filled UPRNs are themselves the product of an upstream address-matching exercise whose error rate the analyst does not observe.

### Major 3. Inference and unit of analysis: no clustering, and the multi-premises rule is unstated.

The estimation sample has 148,594 firms at roughly 101,567 premises — about 1.5 firms per premises — and the regressor is a premises attribute, so outcomes of firms at the same premises share their band, floor area, and local shocks. The manuscript nowhere states how standard errors are computed beyond IRLS defaults; the only clustering remark concerns M5's 20 sections. The headline CI (band F 1.385-3.009 on 35 events at F) is exactly the kind of interval that widens under premises-level clustering. Required: cluster standard errors at the premises (or registered-address) level in M1, M1s, M4b, and the threshold path, or demonstrate that doing so is immaterial. Second, Table A3 shows 150,149 pairs for 150,018 companies: some companies match more than one premises, and the rule selecting the premises (and hence the band) that enters estimation is never stated. State it, and count the affected firms.

### Major 4. "Owner-occupied" is the wrong word, and tenure is the missing dimension.

The abstract, Section 4.6, and the conclusion describe the surviving estimand as "owner-occupied, premises-based small firms." The join condition establishes that the registered office coincides with the trading premises. It establishes nothing about tenure. The dominant sectors in the primary sample — pubs, restaurants, hotels, shops (Table 5) — are heavily leasehold; a tenant publican whose registered office is the pub satisfies the filter perfectly. This is not pedantry, for two energy-economics reasons. First, tenure governs the incentive structure around the energy attribute (the landlord-tenant split-incentive problem is one of the field's canonical frictions), so an estimand statement that silently asserts owner-occupation misdescribes the population's exposure to efficiency incentives. Second, for leased premises the band partly reflects the landlord's investment behaviour and MEES exposure, not the sample firm's, which changes what the F-band association can mean. Required: replace "owner-occupied" with an accurate term ("owner-operated" or "firms registered at their trading premises") throughout, state explicitly that tenure is unobserved, and add two or three sentences on what this implies for interpreting the gradient. The manuscript already uses "owner-operated" correctly once in Section 4.6; make that the consistent term.

### Major 5. The mechanism does not explain "every feature" of M4, and the surviving association needs an economic interpretation — including what the M6 null implies.

Two parts.

(a) Section 5.4 claims: "The mechanism assembled in Section 4 explains every feature of this table." It does not obviously explain band G. Under contamination of A/B (plus the reference category C), band F falls spuriously below 1 (0.625) — consistent. But band G in M4 is 1.564 and significant, i.e., the genuine positive gradient survives at G while inverting at F. The asymmetry is presumably compositional — G premises are small, old buildings (median 134 m², the paper's own Section 3.1) that agents and their neighbours do not occupy — but the paper neither notices nor explains it. Either explain the F/G asymmetry within the mechanism (a tabulation of agent-hosted match shares by band would do it) or temper the sentence.

(b) The paper deliberately withholds causal claims for M1, which I respect. But an association presented in this journal still needs an economic reading, and the paper's own robustness results constrain it: M6 finds all band-by-intensity interactions null — the gradient is no steeper in energy-intensive sectors. If the F-band association ran through energy operating costs, one would expect it to steepen with sectoral energy intensity, especially over a sample period containing the 2021-2024 price shock. The null therefore points away from the energy-cost channel and towards band F as a proxy for building quality, location, landlord type, or premises vintage. The paper reports the null (Section 5.6) but never confronts what it implies for the one substantive association it advertises. One paragraph in Section 5.6 or 8 is required: state the candidate channels, note which the M6 null disfavours, and adjust the Guin et al. parallel in Section 1.1 accordingly (their arrears result is also consistent with non-energy quality channels, a point their paper debates and yours should echo).

---

## MINOR comments

1. **MEES treatment: the descriptive-only stance is correct, and the mechanical-compliance interpretation is right — keep it.** Three additions. (i) The PRS Exemptions Register is open data; exempted F/G lettings continue lawfully, so it offers a partial discriminator between compliance and non-lodgement that the paper says cannot be separated — at minimum cite it and say whether its coverage is usable. (ii) A letting can proceed on an existing valid certificate (ten-year validity), so let-transaction lodgements are a flow of new certificates, not a census of lettings; add one sentence. (iii) Table A4 shows a strong secular decline before the policy (24.0% in 2012 to 10.41% in 2017); the text should note that the 2018 step (10.41 to 3.61) is large relative to that trend rather than letting the reader infer it.

2. **Asset rating vs operational performance.** Section 2.2 correctly calls the asset rating "modelled," but the paper should say explicitly that non-domestic asset ratings are standardised-occupancy modelled ratings, distinct from measured consumption (the operational rating of Display Energy Certificates), and that the modelled-actual performance gap is documented. This bounds how far the band can proxy energy costs and belongs beside the Major 5(b) discussion.

3. **Assessment heterogeneity.** Non-domestic EPCs are produced at different assessment levels (SBEM vs dynamic simulation for complex buildings) by assessor tier; band distributions differ across them. One sentence acknowledging this, with the field available in the register if it is, would pre-empt the obvious question.

4. **UPRN coverage is vintage-dependent** (near-universal for recent lodgements, back-filled for older ones), so address-keyed premises skew old. Say so in Section 3.1; it interacts with Major 2(c).

5. Section 4.6's SIC placeholder finding (99999/98000 mislabelling ~97,000 companies) is genuinely useful to anyone who touches these codes and is well placed. No change; flagging it as a strength.

6. The Gazette nulls (Section 5.7) are handled honestly and the power arithmetic is transparent. No change.

7. Section 7.3's VOA suggestion is right. Given the paper's "match precision as a rate: not quantified" gap (RESULTS Section 6), even a small clerically scored sample against the VOA rating list (say 200 pairs) would convert two of the paper's lower bounds into rates and materially strengthen Section 4.3. I encourage but do not require this for revision.

8. Table 6 reports 1,332 events in the primary sample while M1 has 1,131 in the estimation sample; both are correct, but a footnote reconciling the two (covariate-completeness attrition) would prevent a careless reader's arithmetic complaint.

9. Figure 4 panel (c) is the paper's best exhibit and should be advertised in the abstract's final sentence alongside the checklist. The visual abstract is effective.

10. Minor wording: Section 2.2 "banded A+ (net zero or better) through G" — for non-domestic certificates A+ denotes an asset rating of zero or below; "net zero or better" is acceptable shorthand but consider the precise definition in a footnote.

---

## Recommendation

**Major revision.**

The artefact is real, well measured, and important to this readership, and the demonstration is the cleanest I have seen of a linkage-induced sign reversal. But the paper currently faces away from Energy Economics' audience (Major 1), omits EPC-specific measurement structure that bears on its surviving association (Major 2), reports headline intervals without premises-level clustering (Major 3), mislabels its estimand's tenure (Major 4), and overclaims the mechanism's completeness while leaving its one substantive association economically uninterpreted (Major 5). All five are fixable without new data, and none threatens the central result. I would expect to support publication after a serious revision along these lines.
