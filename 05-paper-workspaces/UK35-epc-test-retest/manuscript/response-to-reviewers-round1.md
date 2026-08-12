# UK-35 response to reviewers (round 1). SUPERSEDED, HISTORICAL RECORD ONLY

This letter answers the round-1 panel on a draft that no longer exists. It is retained
as an audit trail and is not part of the submission. Many of the claims it defends were
withdrawn by the later protocol-v2 run and must not be reinstated from here: the live
letter is manuscript/response-to-reviewers.md, the withdrawn strings are listed in
attacks/WITHDRAWN.txt, and the verdicts are in attacks/V2-RUN.md.

---


The draft titled "The Unstable Label" was read by a six-part panel. Three referees returned it for
major revision: R1, an energy-performance-certificate and buildings-measurement specialist; R2, a
measurement-reliability statistician working from the psychometric side; and R3, an editor-adjacent
generalist assessing contribution, fit and desk-reject risk for Nature Energy and Energy Economics.
In parallel three verification passes ran against the paper's own pipeline: an adversarial
number-verifier whose only task was to reconcile every figure against the stored outputs, an S5
reference-verification pass over all nineteen citations, and an S5 novelty re-scan of the paper's
central priority claim.

Nothing was conceded on the strength of the reports alone. Every material finding was recomputed
against the stored 7 by 7 count matrices in `results/reliability.json` before any text was altered.
The referee follow-ups are computed in `code/07_reliability_extra.py`, written to
`results/reliability_extra.json`, and documented in the "Finding 4a" section of `RESULTS.md`; the
recompute is deterministic at seed zero and reproduces the JSON identically ex-runtime. Where a
number is quoted below it is quoted with the file it came from.

The honest summary is short. The measurement result is unchanged and every figure reconciles: the
adversarial pass found no blocker and no major, and its three findings were minor precision items.
Two things changed substantively. First, the novelty claim was narrowed. The re-scan found that
Crawley and colleagues (2019) had already run a census-scale repeat-pair test-retest on the same
England and Wales register at 1.6 million dwellings, so the paper no longer claims to be first at
census scale and re-grounds its novelty on the renovation-confound restriction, the cross-register
comparison and the statutory-flip translation. Second, the "renovation-proof floor" was split into
an assumption-free part and a symmetry-assumption part, because the single phrase conflated two
different quantities. Beyond those, a boundary-specific noise-attributable floor was added; Gwet's
AC1 and AC2 and the Bowker and Stuart-Maxwell symmetry tests were added; a hero figure was added;
and the primary target was moved to Energy Policy on the referees' fit advice. The direction of the
finding is unchanged; the paper is narrower, more precise and re-homed.

## Adversarial number-verifier

The verifier reconciled the headline decomposition, the kappa ordering and the flip shares against
the stored matrices and returned no blocker and no major. The diagonal agreement 142,006 / 207,217
= 0.6853, Cohen kappa 0.574, the towards-A share 0.2799 and towards-G share 0.0348, the
proposed-EPC-C flip 29,624 / 207,217, and the unweighted < linear < quadratic kappa ordering all
reconciled. Three minor precision items were raised and all three are corrected.

### 1. "At least 7.0 per cent" rounded up across an "at least" threshold

Confirmed and corrected. The symmetric-noise floor is 2 x 0.034775 = 0.069550, which is 6.96 per
cent, not 7.0 per cent (`reliability_extra.json`, `decomposition_confirmation.england_wales_headline.computed.symmetric_noise_floor_2sG`
= 0.06955). Rounding an "at least" bound up to 7.0 overstates it. The abstract, introduction and
Section 4.1 now carry "at least 6.96 per cent" for England and Wales; the French figure 6.52 per
cent (2 x 0.032604) was already clean and is unchanged.

### 2. The reweighted French G-ban flip

Confirmed and corrected. The register-reweighted French G-ban flip is 1.382 per cent, stated as
1.38 per cent (`RESULTS.md`, Finding 3, "its reweighted rental-ban flips are G 1.38 per cent"), not
1.4 per cent. The unweighted 1.58 per cent rounding to 1.6 per cent is retained where the unweighted
figure is quoted, and the two are now distinguished wherever the G-ban flip appears.

### 3. The "79 per cent missing" generator field was not in any output

Confirmed and corrected. The manuscript's "79 per cent" null rate for the French main-heating
generator-type field was a carried-over figure not present in any results file. It was recomputed:
the field `type_generateur_chauffage_principal` is null or empty for 2,992,134 of the 3,857,497
open-data rows, a null rate of 77.6 per cent (`reliability_extra.json`,
`generator_field_missingness.open_data_raw_null_rate` = 0.775667). The manuscript and RESULTS.md now
carry 77.6 per cent and cite the file; the paired-subset null rates (87.4 per cent on the first
certificate, 77.4 per cent on the second) are recorded there as well, which is why the restriction
uses this field as a non-contradiction filter rather than an equality filter.

## S5 reference verification

The pass verified all nineteen references against public abstracts, landing pages or full text with
no paywall bypass. Thirteen confirmed clean, four needed a specific fix, and two were flagged as
problems. The two problems are the load-bearing ones and are treated first.

### 4. Crawley and colleagues (2019) was materially mischaracterised

Confirmed and corrected, and this is the single most consequential reference finding. The
manuscript described reference [7] as a "forward-uncertainty study" that "perturbs inputs and
observes the modelled output," and set the paper up as its "empirical dual." That is wrong. Crawley
and colleagues took the 1.6 million England and Wales dwellings carrying exactly two certificates in
the open register and fitted a measurement-error model to the observed spread between the two real
ratings, reporting 48 per cent of dwellings in the same band on re-assessment, 33 per cent higher
and 19 per cent lower. It is an empirical, census-scale, same-register repeat-pair design, closer in
kind to the present study than the manuscript admitted. The Introduction and Section 2.1 were
rewritten to describe it correctly, the "forward-uncertainty" characterisation is withdrawn in text,
and the delta was re-derived. This feeds directly into the novelty narrowing below.

### 5. Reference [19] was an orphan

Confirmed and corrected. The BRE RdSAP documentation entry appeared in the reference list but no
`[19]` marker appeared in the body, while Sections 4.5, 5.6 and 6.4 discussed RdSAP 10 and the
RdSAP revisions without a citation. The marker was inserted at the RdSAP-methodology mentions so the
entry now supports the sentences it was listed for.

### 6. Four references corrected for precision

Confirmed and corrected, all four. Reference [2] now carries the exact GOV.UK title of the DESNZ
2025 privately-rented consultation rather than a paraphrase. Reference [5] (EMF-ECBC Energy
Efficient Mortgages Initiative) is cited as a continuously-updated web resource accessed 2026 rather
than as a discrete dated 2023 publication, because it is an ongoing initiative hub. Reference [8]
(UFC-Que Choisir 2022) now reads "tens of diagnostics across a handful of dwellings" rather than
"tens of dwellings," matching the audit's actual scope of 34 diagnostics across 7 houses. Reference
[14] (MHCLG EPC open data) now uses the current canonical URL to which the cited address permanently
redirects.

## S5 novelty re-scan: verdict NARROW

The re-scan of the "first census-scale, cross-register measurement" claim returned NARROW. The
census-scale half is refuted by Crawley and colleagues (2019); the cross-register half survives.

### 7. The census-scale priority claim is withdrawn and the novelty is re-grounded

Confirmed and narrowed. The manuscript asserted a first-census-scale claim in the abstract,
introduction, Section 2.1 and conclusion, in one place as "three to four orders of magnitude larger
than any prior audit." That is refuted: Crawley and colleagues measured band-level test-retest
disagreement on 1.6 million England and Wales dwellings, roughly eight times the present study's
207,217 English pairs, on the same register. The unqualified census-scale claim is withdrawn
throughout. The novelty is re-grounded on the three elements the re-scan confirmed are not
pre-empted: the explicit attack on the renovation confound through the short-interval,
characteristics-identical restriction with the residual reported under it (Crawley handle renovation
only through an implicit monotonicity assumption, so their 33 per cent upward mass mixes renovation
with noise); the cross-register comparison, run on two national registers of different construction,
which no prior work does and which Crawley themselves flagged as a gap in 2019; and the systematic
translation of the residual into flip shares at several named statutory boundaries rather than a
single illustrative crossing probability. Section 2.1 now states the claim in exactly that narrowed
form and adds a direct comparison the correction made available: the raw England and Wales same-band
rate of 48.5 per cent (the complement of the raw 51.5 per cent disagreement) sits alongside
Crawley's 48 per cent, which the paper can now cite as corroboration rather than talk past.

### 8. Near-neighbour works added to Section 2.1

Added. Jenkins, Simpson and Peacock (2017), a United Kingdom mystery-shopper test-retest on 29
dwellings with almost two-thirds varying by at least two bands, is added as the UK analogue of the
French consumer audits. Yuan and Choudhary (2023), a real repeat-certificate reliability study on
non-domestic England and Wales buildings, is added as the most recent same-register precedent, with
the paper distinguished by its domestic-stock scope and cross-register design.

## R1, energy-performance-certificate and buildings specialist

### 9. The "renovation-proof floor" phrase conflated two quantities

Confirmed and split. This was R1's load-bearing point and R3 raised it too. The phrase
"renovation-proof symmetric-noise floor of at least 7.0 per cent" fused an assumption-free quantity
with an assumption-laden one. The share moving towards G, s_G, is renovation-proof on its own,
because no renovation can make a dwelling worse: it is 3.48 per cent in England and Wales and 3.26
per cent in France (`reliability_extra.json`, `decomposition_confirmation`, `share_towards_G_s_G` =
0.034775 and 0.032604). Doubling it to bound symmetric noise, 2 s_G, is valid only if the noise is
symmetric. The two are now separated everywhere. The load-bearing sentence is the assumption-free
one: at least 3.5 per cent (France 3.3 per cent) change band for reasons no renovation can explain.
The 6.96 per cent (France 6.52 per cent) figure is presented as the "symmetric-noise floor" that
holds only under a stated symmetry assumption, and Section 4.1 now names the asymmetric mechanisms
that could break it, regression to the mean, second-assessor generosity and version-default drift.

### 10. The flip share reads as a stock misclassification rate

Confirmed and corrected. The 12.4 to 14.3 per cent figure is a per-reassessment share on the
selected no-recorded-change repeat-pair population, not a claim that 12 to 14 per cent of the stock
is misclassified. The denominator is now stated explicitly in the abstract and Section 7.1, and the
register-wide reclassification exposure is named as a separate deferred quantity that this gate does
not compute.

### 11. A retrofit-catch table and the composite nature of the residual

Added, and addressed by reframing. Section 7.4 now concedes that part of the surviving towards-A
mass is real improvement invisible to a description-string match, and names the residual as
composite, assessor discretion plus unpublished RdSAP inputs (secondary heating, lighting fraction,
controls, thermal bridging, party-wall treatment, wall U-value within the same descriptive category)
plus any residual unrecorded change, rather than "assessor noise." That composite framing is now
surfaced in the introduction contribution paragraph as well, not left to the discussion.

### 12. The France "more reliable" artefact

Addressed by reframing. R1 correctly noted that a French pooled 17.4 per cent against an English
31.5 per cent invites a false reading that French certificates are twice as reliable. Section 6.2
and the abstract now state that the two figures are not a reliability ranking: the French rate is low
because 82 per cent of French headline pairs fall within ninety days, where the register shows a
steep interval gradient (13.99 per cent at 1 to 90 days rising to 37.42 per cent at 366 to 730 days),
and because the French restriction is weaker (no walls, roof or windows description published). The
two estimands differ in effective window as well as in restriction strength, and that is now stated
where the numbers first appear.

### 13. The same-day England and Wales anomaly

Addressed by recomputation. The same-day pairs, excluded from the headline, are net-worsening in
both registers: in England and Wales 27.99 per cent move towards G against 3.91 per cent towards A
(n 137,915), and in France 14.03 per cent towards G against 0.88 per cent towards A (n 218,618)
(`reliability_extra.json`, `same_day_downward_correction`). Rather than a UPRN key-quality artefact,
this is a directional correction process, and it is now reported as such and used to qualify the
symmetric-noise floor (see item 17). The same-day pairs never enter the headline band, which
requires a gap of at least one day.

### 14. Policy-boundary provenance

Confirmed and corrected. The proposed English band-C floor is now pinned as consultation-stage and
not enacted, matching reference [2]. The recast EPBD residential requirement is described as an
average primary-energy-reduction trajectory rather than a fixed letter threshold, and no EPBD flip
share is computed or claimed; the mandated EPC rescaling and harmonisation due 2026 to 2029 is noted
as a future boundary move, which strengthens rather than weakens the paper's point that the boundary
is where the noise lives.

## R2, measurement-reliability statistician

### 15. Separate the raw flip share from the noise-attributable flip floor

Confirmed and split, and recomputed. R2's central point was that the 12.4 to 14.3 per cent flip
share was borrowing a "noise" framing it had not earned, because most crossings are upward. A
boundary-specific noise floor was computed at each statutory line from the transition matrices. At
the proposed English band-C boundary on the characteristics-identical headline population the raw
flip is 14.32 per cent, of which 91.9 per cent of crossings are upward, and the noise-attributable
floor, twice the downward-crossing share, is 2.32 per cent (down 2,406 of 207,217)
(`reliability_extra.json`, `boundary_noise_floors.england_wales.headline_char_identical_within_method.band_C_PRS_2030`:
`raw_flip_share` 0.143222, `upward_fraction_of_crossings` 0.91893,
`noise_attributable_floor_2xdown` 0.023222). The paper now states the two plainly: 14.3 per cent
(12.4 per cent reweighted) is the share whose legal mandate status differs between two certificates
regardless of cause, and about 2.3 per cent is the share that flips for reasons no renovation can
explain. The same split is computed at the MEES-E line and at the three French rental-ban lines and
tabled in Finding 4a.

### 16. The direction condition on phi = 2 s_G

Confirmed and added as a caveat. The bound phi = 2 s_G is a valid lower bound on symmetric noise
only if the downward-disagreement is not itself net-worsening. The same-day evidence in item 13 shows
a directional worsening-correction process; if any of that leaks into the 1-to-730-day pairs, s_G is
inflated and phi = 2 s_G overstates rather than understates the symmetric-noise component. Section
4a now states this explicitly and notes the compensating boundary-censoring effect in a D and
E-skewed stock, where near-G dwellings can only be noised upward. Where the downward moves are
directional, phi is read as a bound on total non-improving instability rather than on symmetric noise
specifically.

### 17. Landis and Koch benchmarks belong only on unweighted kappa

Addressed by reframing. The adjectival benchmarks were calibrated for the unweighted coefficient, so
Section 2.2 now applies them only to unweighted Cohen kappa (0.574 England and Wales, 0.757 France),
which is foregrounded as the reliability verdict, and reports the weighted coefficients (0.82, 0.89)
as a descriptive foil whose magnitude is not benchmark-comparable rather than as "substantial" or
"almost perfect."

### 18. Bowker and Stuart-Maxwell symmetry tests

Added, recomputed from the matrices. The directional drift the paper had stated by eyeball (21,971
D-to-C against 2,281 C-to-D in England and Wales) is now formalised. Both the Bowker test of
symmetry and the Stuart-Maxwell test of marginal homogeneity reject overwhelmingly on both headline
matrices: England and Wales Bowker chi-square 39,938 on 20 degrees of freedom and Stuart-Maxwell
38,049 on 6; France Bowker 8,469 on 20 and Stuart-Maxwell 7,774 on 6; p below 1e-300 in all four
(`reliability_extra.json`, `marginal_symmetry`). The Bowker degrees of freedom are 20 not 21 because
the A-to-G off-diagonal pair is empty in both headline matrices. The second certificate is
systematically better-banded than the first, at overwhelming significance.

### 19. Gwet's AC1 and AC2 alongside kappa

Added, the highest-value statistical addition R2 requested. Because Cohen's kappa is depressed by the
D-dominated marginals (the kappa paradox), Gwet's chance-corrected coefficients are reported beside
it: England and Wales Gwet AC1 0.641 against Cohen 0.574, quadratic-weighted AC2 0.963 against
quadratic kappa 0.822; France AC1 0.802 against Cohen 0.757, AC2 0.975 against 0.891
(`reliability_extra.json`, `agreement_coefficients`). The substantive reading is unchanged and if
anything strengthened: chance-corrected agreement on the ordered scale is high precisely because
almost all disagreement is a single band, which is exactly the wobble that crosses a statutory line.
The French pooled and maison-only coefficients and the raw unrestricted coefficients are tabled
there too.

## R3, editor-adjacent generalist

### 20. Fit and target journal

Addressed by re-targeting. R1 and R3 both judged the Nature Energy desk-reject risk high. The
primary target is now Energy Policy, with Energy and Buildings and Energy Economics as the ladder and
Nature Energy retained only as an aspirational reach. The manuscript header records the change.

### 21. Lead the abstract with the survivor, not the pre-attack number

Addressed by reframing. The abstract now opens on the post-attack figures, the register-reweighted
retrofit-stripped 24.8 per cent, the assumption-free 3.5 per cent floor and the 12.4 to 14.3 per cent
flip, and presents the raw 51.5 per cent as the start of the attack walk-down rather than as the
headline. The French leg leads with the pooled 17.4 per cent stated in the same breath as its
known-low-floor status, with the clean maison-key 23.4 per cent given alongside.

### 22. "Census-scale, cross-register" conflated two different scopes

Confirmed and corrected. Census scale is true only for England and Wales; France is a 34-of-96
departement subset on an address-key workaround, with a weaker restriction and a short effective
window (82 per cent of pairs within ninety days). Section 3.1 now describes the study as census-scale
in England and Wales and at scale on a second national register, with France positioned as a
weaker-restriction, short-window corroboration of the within-register logic rather than an equal
replication.

### 23. A hero figure

Added. The manuscript carried nine tables and no figure. One hero figure was added, generated
deterministically from `reliability.json`: the England and Wales transition-matrix heatmap with the
D-to-C against C-to-D asymmetry highlighted at the proposed band-C line. Several tables were demoted
to appendix and supplementary material to make room.

### 24. Literature strand on certificate reliability

Added. The certificate-reliability, assessor-consistency and performance-gap strand is now
represented, together with the near-neighbour works from the novelty re-scan (Jenkins and colleagues;
Yuan and Choudhary), and the S5 pass verified the additions.

### 25. The title over-claimed relative to a weakened result

Addressed. With 68.5 per cent of England and Wales pairs agreeing exactly and quadratic kappa 0.82
to 0.89, "The Unstable Label" overstated the finding. The title is now "Reliable to a Band, Decisive
at the Boundary: Repeat-Certificate Test-Retest Error in National Energy Registers," which states
both halves of the result the revision makes precise: agreement is high one band wide, and the error
is decisive exactly where a statutory boundary sits.

### 26. Trim the pre-registration meta-narrative and fold the marginal registers

Addressed. The "named before the attack" pre-registration statements, previously repeated across five
sections, are reduced to the two places they carry weight. The Scotland and Netherlands material and
the assessor-identifier-absence finding are consolidated into a "what open registers permit"
treatment rather than threaded through the analysis sections.

## Closing

The revision increased the paper's honesty and its precision. The measurement result is unchanged:
across 207,217 characteristics-identical short-interval England and Wales pairs and 117,624 in
France the band changes with no recorded change to the dwelling, the pre-specified renovation and
selection attacks weaken the raw rate without overturning it, and what survives is directional and
mandate-relevant. Every figure reconciles against the stored matrices, and the two largest changes
are stated plainly: the novelty claim was narrowed after the re-scan found Crawley and colleagues
had already run a census-scale repeat-pair test-retest on the same register, and the renovation-proof
floor was split into an assumption-free 3.5 per cent and a symmetry-assumption 6.96 per cent. The
paper no longer claims to be first at census scale; it claims the renovation-confound restriction,
the cross-register comparison and the statutory-flip translation, which the re-scan confirms are not
pre-empted. The boundary-specific noise floor, the Gwet coefficients and the two symmetry tests are
new and computed from the released matrices; the hero figure is new; and the paper is re-homed at
Energy Policy where the referees judged it fits. The recompute is deterministic at seed zero and
released as `code/07_reliability_extra.py` with `results/reliability_extra.json`, so every number in
this document can be checked independently of our description of it.
