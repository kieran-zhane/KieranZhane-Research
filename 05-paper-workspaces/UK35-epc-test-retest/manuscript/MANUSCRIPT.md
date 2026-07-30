# Reliable to a Band, Decisive at the Boundary: Repeat-Certificate Test-Retest Error in the England and Wales and French Energy Registers
Target journal: Nature Energy (stretch), with Energy Economics and Energy Policy as the working ladder
Manuscript type: Analysis (two-register measurement audit)
Status: Draft for submission. Pre-specified attack outcome: weakened, not overturned. The abstract carries the least-favourable defensible cut in each register. All reported figures are produced by a deterministic seeded pipeline on the open England and Wales domestic EPC register and the French ADEME DPE open register, and are frozen in the project results file.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Rental mandates in England and France, the recast EU buildings directive and green mortgages treat the energy label as a fixed property of the dwelling. We measure how often the same dwelling receives a different band on two certificates lodged close together with no recorded change, in two national registers: England and Wales, and France. Two attacks were pre-specified before the statistic was computed, unrecorded renovation and selection into re-certification, and both land. In England and Wales the raw short-interval disagreement rate of 51.5 per cent falls to 31.5 per cent on 207,217 characteristics-identical, within-method pairs, and to 24.8 per cent once the pair population is reweighted to the register and retrofit-programme recertifications are removed; in France it falls from 39.9 to 17.4 per cent pooled on 117,624 pairs, and is 23.4 per cent on the clean single-house address key. The outcome is weakened, not overturned. Because renovation cannot worsen a dwelling, the downward share is a renovation-proof floor of 3.5 per cent, or at least 7.0 per cent under symmetric noise (France 6.5 per cent). Disagreement is near-flat in elapsed time in England and Wales (30.6 per cent within ninety days; the 91-to-365 and 366-to-730 day bins, 33.5 and 33.1 per cent, are not statistically distinguishable). Quadratic-weighted agreement is high (0.82 and 0.89) because almost all disagreement is one band, but statutory thresholds sit between adjacent bands: 12.4 to 14.3 per cent of these English pairs flip the proposed private-rented EPC C mandate, and 1.4 to 6.8 per cent flip a French rental-ban line. Statutory thresholds sit on a noisy instrument.

## 1 Introduction

The domestic energy performance certificate is a single letter, A to G, and a growing body of law treats that letter as a stable characteristic of the building it describes. In England and Wales the Minimum Energy Efficiency Standards prohibit the grant of a new tenancy on a privately rented dwelling below band E [1], and the government has consulted on raising the privately rented floor to band C by 2030 [2]. In France the loi Climat et Résilience withdraws the right to let a dwelling classified G from January 2025, F from 2028 and E from 2034 [3]. Across the European Union the recast Energy Performance of Buildings Directive sets stock-wide trajectories keyed to the certificate distribution and requires the worst-performing segment of the stock to be renovated first [4]. Beyond regulation, the certificate has become a financial input: energy-efficient mortgage products price or condition lending on the letter band, and portfolios are increasingly reported against it [5]. Each mechanism assumes that the band is a property of the dwelling rather than of the assessment, so that two competent assessors inspecting the same unchanged dwelling would return the same letter.

The certificate is produced by a surveyor who records fabric, heating and geometry inputs and runs them through a national calculation engine. The letter is the output of a measurement instrument, and every measurement instrument has a test-retest error. The natural experiment that reveals it is already present in the national registers: dwellings certified more than once. A dwelling recertified within a short window, with no recorded change to its fabric, heating or floor area, should receive the same band twice. Where it does not, and where the disagreement cannot be attributed to genuine renovation, the register is measuring the instrument against itself.

The evidence base is uneven across the two countries this paper studies, and the asymmetry is the reason for the design. For England and Wales it is substantial. Hardy and Glew catalogued errors in the domestic certificate database and estimated that a large fraction of records carry at least one incorrect field, from single certificates checked against internal-consistency rules rather than from paired re-assessments [6]. Crawley and colleagues went further and ran the repeat-certificate design at scale: they took the 1.6 million England and Wales dwellings holding exactly two certificates, reported that 48 per cent keep the same band while 33 per cent move up and 19 per cent move down, identified the noise scale from the downward tail on the argument that upgrades cannot worsen a rating, and translated the result into threshold-crossing probabilities framed explicitly against the minimum-standard regime [7]. Smaller commissioned studies reach the same qualitative conclusion by recruiting dwellings and buying repeat assessments: a United Kingdom mystery-shopper study commissioned four assessments each of 29 dwellings and found almost two-thirds varying by at least two bands [8], and French consumer-association audits have documented the same instability on a handful of dwellings [9]. For France, by contrast, there is no register-scale measurement at all. The French supreme audit institution reviewed the diagnostic de performance énergétique in June 2025, judged the instrument immature and unreliable, and attributed divergence between diagnosticians to an imprecise method, limited time on site, owner pressure, missing supporting documents and insufficient training; it did not quantify that divergence and did not analyse the national register for repeat certificates [10]. At European level a cross-testing exercise applied one member state's certification method to another member state's buildings on 147 recruited buildings across ten member states and found that different methods and assessors return markedly different results [11], which is a cross-method exercise on recruited buildings rather than a measurement built from the certificates the registers themselves publish.

This paper supplies the missing register-scale measurement for France, repeats it in England and Wales where a large prior exists to be tested against, and expresses both in the currency the law uses. We build every consecutive same-dwelling certificate pair in the England and Wales domestic register and in the French ADEME register, restrict to pairs lodged 1 to 730 days apart under the same calculation method with identical recorded characteristics, and measure how often the letter band changes and how often that change crosses a statutory mandate boundary. The statistic and the two attacks on it were named before either was computed. Scope is stated once and holds throughout: this is a two-register audit, England and Wales at census scale and France at scale on the national address key over a pre-registered subset of 34 departments, and the two legs are not equivalent in either coverage or the strength of the characteristics restriction available.

The contribution has five parts, in descending order of how much weight they bear. First, and the reason the France leg leads, this is the first measurement of test-retest reliability of the French DPE built from the repeat certificates the national register itself publishes; the state auditor named the reliability problem a year before this study and did not measure it [10], and Crawley and colleagues observed in 2019 that no equivalent quantification existed for any country other than England and Wales [7]. Second, the characteristics-identical restriction is an empirical test of the identifying assumption the largest prior study had to make rather than test: Crawley and colleagues state that upgrades cannot be identified dwelling by dwelling because the fabric and heating fields carry the same error as the ratings, and fall back on a distributional monotonicity argument [7]; we hold built form, property type, floor area and the published fabric and heating descriptions identical, show what that costs (51.5 to 31.5 per cent, with the improving share collapsing from 44.1 to 28.0 per cent while the worsening share barely moves, 5.2 to 3.5 per cent), and report that their identification survives directionally. Third, we document which registers retain the material to audit themselves: England and Wales keeps superseded certificates under a stable dwelling key at no additional cost; France purges replaced certificates, so its own linkage field resolves for none of them; Scotland's published extract retains one certificate per dwelling; the Netherlands offers no anonymous route. Fourth, we characterise the repeat-pair population as selected and reweight it to the register, which is what makes 24.8 rather than 31.5 per cent the honest English number. Fifth, on the measurement itself, we report boundary-specific renovation-proof noise floors, formal tests of marginal symmetry, prevalence-robust agreement coefficients, and the two instrument-vintage breaks as dated objects rather than pooled noise.

We preview the result at the honest, post-attack level. Both pre-specified attacks have real teeth. The raw short-interval disagreement rate is 51.5 per cent in England and Wales and 39.9 per cent in France; the characteristics-identical restriction takes them to 31.5 and 17.4 per cent, and the selection reweighting takes the English figure to 24.8 per cent. What survives is large, directional and mandate-relevant. Because renovation cannot move a dwelling to a worse band, the downward share alone is an assumption-free renovation-proof floor of 3.5 per cent in England and Wales and 3.3 per cent in France, which becomes at least 7.0 and 6.5 per cent under an assumption of symmetric noise; and 12.4 to 14.3 per cent of English no-recorded-change pairs differ in mandate status across the proposed band-C line. The paper is an internal-consistency audit of the instrument, label against label on the same dwelling. It makes no metered-consumption claim and no causal claim; it reports transition matrices, agreement statistics, directional decompositions and threshold-adjacency shares only.

## 2 Related work and position

### 2.1 The nearest prior, and what it did and did not do

The closest work on both data and construction is Crawley and colleagues [7], and an accurate statement of what they achieved is the precondition for stating what is left. They identified the 1.6 million England and Wales dwellings holding exactly two certificates in the open register, eight times the size of the present study's English headline population, and used the observed disagreement between the two real ratings to fit a measurement-error model, reporting 48 per cent of dwellings in the same band on re-assessment, 33 per cent higher and 19 per cent lower. Their raw same-band share of 48 per cent is directly comparable to the present study's raw same-band rate of 48.5 per cent on the unrestricted England and Wales repeat pairs, the complement of our raw 51.5 per cent disagreement, and the two agree closely.

Three features of that study pre-empt claims this paper might otherwise have made, and we state them plainly. First, the identification is theirs. Crawley and colleagues assume that where a rating decreases on re-assessment the difference is measurement error alone, since upgrades are very unlikely to reduce a rating, and fit separate half-Gaussian scales to the downward and upward tails, taking the downward scale as the noise scale; the monotonicity argument that renovation cannot worsen a rating, which they in turn adopt from earlier Dutch retrofit analyses of certificate records, is exactly the argument behind the renovation-proof floor used here. Ours is that idea moved from the continuous rating score to the band scale and applied at each statutory boundary, not a new identification. Second, the translation to thresholds is theirs. They do not give a single illustrative crossing probability; they report that 24 per cent of band E dwellings may achieve a D by chance and 15 per cent of band D dwellings may achieve a C by chance, and their abstract headlines that 24 per cent of band D homes are rated band C, framed explicitly against the minimum-standard letting bans. That is the same D-to-C line this paper headlines, and the boundary framing is theirs. Third, they already flag the step change in the band distribution at the E to D boundary and suggest it could reflect a target to achieve band D.

What they state they could not do is the opening this paper occupies. Crawley and colleagues write that it is not possible to identify upgrades reliably on an individual dwelling basis, because the available information on building fabric and heating system is subject to the same type of error as the ratings themselves, and they therefore rely on the distributional assumption rather than a per-dwelling restriction. They impose no interval restriction, apply no characteristics-identical restriction, do not treat the repeat-pair population as selected, and run one register. This paper does the per-dwelling restriction they set aside and reports the price of it: the restriction removes disagreement asymmetrically, stripping upward moves while leaving the downward mass almost intact, which is what a valid characteristics restriction should do and which corroborates their identifying assumption rather than replacing it. The right frame for this paper against theirs is an empirical audit of an identifying assumption, plus its first extension to a second register, not a new discovery. Hardy and Glew remain the complementary reference point [6]: their object is the error content of a single certificate against consistency rules, which is a different and non-paired quantity.

### 2.2 Cross-country variation: methodology mapping and cross-method testing

Two literatures already carry the words "cross-country" and "EPC variation", and the novelty claim here has to be worded around both. Semple and Jenkins compare certificate assessment across six European Union countries including the United Kingdom and France, exactly this paper's country pair, cataloguing thirteen distinct assessment methods available for existing residential property and concluding that different countries reach different conclusions about their stocks [12]. That is methodology mapping: no repeat certificates, no same-dwelling comparison, no disagreement rate. The crossCERT project went further and cross-tested certification empirically, applying up to ten member states' methods to the same recruited buildings across 147 buildings in ten member states and reporting that multiple assessors evaluating the same property produce markedly different results [11]. A cross-country, same-building, multi-assessor exercise therefore exists, and any unqualified claim to a first cross-country reliability measurement would be false. The distinction we rely on is precise and we state it in that form throughout: crossCERT is cross-method testing on buildings recruited for the exercise, of order one hundred buildings, with no statutory-boundary flip shares and no register-drawn selection. This paper measures reliability from the repeat certificates the national registers themselves publish, of order one hundred thousand pairs per register, and the word register is doing explicit work in that sentence.

### 2.3 Repeat certificates elsewhere in the register literature

The most recent same-construction precedent is Yuan and Choudhary, who compared original against renewed certificates for the same non-domestic buildings in England and Wales and found unchanged buildings rated about ten points better on renewal when the original already cleared the regulatory minimum [13]. That is the same directional improvement-without-works result found here, on non-domestic stock, in a single register, without a renovation restriction or threshold flip shares. Heidenthaler, Leeb and Löffler read the same class of unexplained certificate movement in the opposite direction, using Austrian certificates against archetype expectations to recover unreported renovation and infer an annual renovation rate [14]. Their reading is the honest statement of the tension at the heart of this paper's first attack: movement in certificate records that is not accompanied by a recorded works trace can be read as renovation signal or as instrument noise, and no design that observes only certificates can fully separate them. Our response is not to claim the separation but to bound it, with the worsening share as the renovation-proof floor and the full restricted rate as the upper bound on assessor-and-input instability. A contemporaneous conference paper assesses Danish certificate data over time [15]; we have not been able to obtain its full text at the time of writing and therefore note its existence without characterising its design, and we flag it as the live check on the claim that no comparable repeat-pair reliability measurement exists for a third register.

### 2.4 Bunching at thresholds: the alternative reading of the directional crossings

The single most load-bearing result here is that boundary crossings are overwhelmingly upward, 86 to 92 per cent at every statutory line in both registers. Collins and Curtis supply the alternative explanation and it must be met head on: they document bunching of Irish certificates on the favourable side of band thresholds, present in the post-retrofit distribution but not the pre-retrofit distribution, and conclude that bunching is widespread but not systemic while being unable to separate genuine threshold-targeted retrofit from assessor input manipulation [16]. If crossings cluster at a mandate line because owners or assessors target it, then the upward crossing share here is threshold-targeted behaviour rather than renovation plus noise, and the directional decomposition changes meaning. Crawley and colleagues independently observed a step change at the E to D boundary and offered the same possible reading [7]. We take this seriously in Section 6.2, where we give the evidence that answers part of it and concede the part it does not: the English interval gradient is near-flat, so most disagreement is present within ninety days where threshold-targeted works are least plausible; and, under the bunching reading, threshold-targeted behaviour would inflate upward crossings and suppress downward ones, so the downward-share floor remains a floor. What the bunching reading does change is the interpretation of the large upward mass, which this paper already declines to attribute to renovation alone.

### 2.5 The policy prior: the label as the foundation of a mandate

The policy conclusion of this paper, that statutory thresholds sit on a noisy instrument, is not new as an argument. Organ examined whether the certificate is a suitable foundation for the United Kingdom private-rented minimum standard and concluded that it is not, and that the standard is likely to advantage some landlords and disadvantage others [17]. That paper argues the case from the methodology literature; this paper measures the quantity the argument needs. The French audit reaches a comparable qualitative verdict on the diagnostic de performance énergétique without quantifying it [10]. On the United Kingdom government side, the current accuracy evidence base compares modelled energy use and temperatures against monitored data at large scale to identify weaknesses in certificate assumptions, defaults and assessor practice, in support of certificate reform and the successor calculation model [18]. That is the metered-consumption route, which this study deliberately declines: the design here is an internal-consistency audit, label against label on the same dwelling, and never touches metered consumption. The two routes are complementary and answer different questions, one about whether the model predicts energy use and the other about whether the instrument reproduces itself. A wider literature on certificates against actual consumption reaches its own conclusions about predictive reliability from that first angle [19].

### 2.6 The delta, stated narrowly

We state the novelty claim in the narrowest form that survives the works above, and we withdraw broader forms explicitly. We do not claim to be first at census scale: Crawley and colleagues measured band-level test-retest disagreement on 1.6 million England and Wales dwellings [7]. We do not claim to have originated the renovation-proof identification: the monotonicity argument and the downward-tail noise scale are theirs. We do not claim to be first to translate certificate error into a threshold-crossing probability at the D to C line: they report that too. We do not claim an unqualified first cross-country reliability measurement: crossCERT cross-tested methods on the same buildings in ten member states [11]. What we claim is four things. This is the first register-scale test-retest measurement of the French DPE, on the register the French state itself publishes. It is the first measurement of test-retest reliability built from the repeat certificates the national registers themselves publish in more than one country. It is the first repeat-pair study to hold recorded dwelling characteristics identical per dwelling, which is the operation the largest prior study stated could not be done, and to report what that restriction removes. And it is the first to treat the repeat-pair population as selected and reweight it to the register distribution, which is what turns 31.5 per cent into 24.8 per cent. The register-transparency comparison of Section 3.4 is, as far as our scan found, unoccupied as well. These claims are subject to the programme's mandatory novelty re-scan, which returned this wording, and to obtaining the Danish paper noted above [15].

### 2.7 Methods lineage

The statistical apparatus is standard and long-established. Agreement beyond chance on an ordinal categorical scale is Cohen's kappa [20], with the weighted extension for scaled disagreement that gives partial credit to near-misses [21]. The Landis and Koch adjectival benchmarks were calibrated for the unweighted coefficient, so we apply them only to unweighted kappa and do not carry them onto the weighted coefficients, whose magnitude is reported as a descriptive foil rather than benchmarked [22]. Because Cohen's kappa is depressed when one band dominates the marginals, the kappa paradox, we report Gwet's chance-corrected agreement coefficient alongside it, which is stable under skewed marginals [23]. Interval estimation on the disagreement and flip shares uses the Wilson score interval, which is well behaved for the rare-event flip shares where a normal approximation is not [24]. The selection reweighting uses Kish's effective sample size to carry honest uncertainty through the post-stratification weights [25]. None of these is novel here; the contribution is the object they are applied to.

## 3 Data

### 3.1 Two registers, at census and near-census scale

This is a two-register audit and the two registers are not equivalent. The England and Wales domestic register is analysed at census scale. The French ADEME register is analysed at scale on the national address key, but on a pre-registered subset of 34 departments, under a weaker characteristics restriction because France publishes no walls, roof or windows description, and over a shorter effective window. The French leg is a measurement in its own right, and the first of its kind on that register, but it is not an equal replication of the English census, and the cross-register object we treat as robust is the within-register logic rather than the exact level. Two further registers were examined and are reported as curation and access findings rather than analysis legs, for the reasons in Section 3.4. Table 1 records the provenance of every source.

Table 1. Data provenance. Rows read are the certificate rows present in each source at retrieval. The two analysis registers are England and Wales and France; Scotland and the Netherlands are documented findings, not analysis legs.

| register | source and dataset | licence | access | rows read | role |
|---|---|---|---|---:|---|
| England and Wales | MHCLG Energy Performance of Buildings Data, domestic certificates 2012 to 2026 [26] | Open Government Licence | bulk, read in place on disk | 23,568,263 | analysis (census scale) |
| France | ADEME dpe03existant, DPE logements existants depuis juillet 2021 [27] | Licence Ouverte / Etalab 2.0 | open API, no registration | 3,857,497 | analysis (34 departments) |
| Scotland | Scottish domestic EPC register, quarterly extracts Q2 2016 to Q1 2026 [28] | Open Government Licence | bulk, read in place on disk | 1,500,351 | curation finding, no repeat pairs |
| Netherlands | RVO EP-Online national label register [29] | personal API key required | no anonymous route | 0 | access finding, not retrieved |

The England and Wales register holds 23,568,263 domestic certificate rows, of which 23,263,265 (98.71 per cent) carry a valid numeric UPRN and 23,116,262 remain after exact-duplicate removal, over 17,926,902 distinct dwellings, of which 4,260,624 are certified more than once. It is read in place from the programme's existing on-disk copy and is not duplicated into this workspace.

The French register is retrieved exhaustively per department from the ADEME open interface. The national register holds 15,280,141 rows at retrieval, of which 14,795,919 (96.8 per cent) carry a Base Adresse Nationale (BAN) address identifier. A subset rule, BAN department code lexicographically at or below "33", was fixed before any pair statistic was computed on the subset; it selects 34 departments, including Corsica 2A and 2B, and 3,857,497 rows, about 136 MB, of which 1,391,715 are maisons with a BAN identifier and 2,369,206 appartements with a BAN identifier, 1,781,862 of the latter also carrying a dwelling-level address supplement. Each department file carries a sha256 digest recorded in the data manifest and in the download results file. The download is idempotent and resumable to the full national census; only the pre-registered subset was fetched.

French field names are used in the pipeline and translated once here: identifiant_ban is the national address identifier; type_batiment is the building type (maison, appartement, immeuble); surface_habitable_logement is the habitable floor area of the dwelling; periode_construction is the construction period band; type_energie_principale_chauffage is the main-heating energy carrier; type_generateur_chauffage_principal is the main-heating generator type; complement_adresse_logement is the dwelling-level address supplement; numero_dpe_remplace is the identifier of the certificate that a given certificate replaces; date_visite_diagnostiqueur is the date of the diagnostician's site visit; etiquette_dpe is the letter band.

### 3.2 Keys and pair construction

In England and Wales the dwelling key is the UPRN, a stable national property identifier present on 98.71 per cent of rows. Consecutive certificates on the same UPRN form a pair. The build yields 5,283,737 consecutive same-UPRN pairs, of which 137,915 are same-day and 1,763,705 are 1 to 730 days apart.

In France the register's own replacement key does not resolve in the open data. The field naming the certificate that a given certificate replaces is populated on 9.1 per cent of national rows but points to certificates purged from the open dataset, so it links none of them; 0 of 13,797 sampled links resolved and a deterministic probe of the first five replaced certificate numbers found none anywhere in the open register. Pairing therefore rests on the BAN address key. A maison BAN identifies one dwelling and pairs cleanly. An appartement is disambiguated by its normalised dwelling-level address supplement, and appartement pairs whose recorded floor numbers conflict are excluded as key conflicts, 10,181 in total. The build yields 555,551 consecutive same-key pairs, 281,435 maison and 274,116 appartement, of which 218,618 are same-day and 294,539 are 1 to 730 days apart.

### 3.3 Recorded characteristics available for the restriction

The characteristics-identical restriction can hold identical only the fields each register publishes at certificate level, and the two registers publish different fields, so their restricted rates are not exactly comparable and are not treated as such. England and Wales publishes recorded built form, property type, total floor area, and informative descriptions of main heating, walls, roof and windows; these are complete on the pair population apart from a 3.2 per cent missing-or-not-recorded rate on built form. France publishes habitable surface, construction period and main-heating energy carrier, and a main-heating generator type that is null or empty for 77.6 per cent of the open-data rows in the analysed subset, which is why that field is used as a non-contradiction filter rather than an equality filter; France publishes no walls, roof or windows description, so the French restriction is structurally weaker than the English one. Neither register publishes the many further calculation inputs used by the rating engine, whether the reduced-data procedure used in England and Wales [30] or the French method, so the restricted disagreement is a bounded quantity that reflects those unpublished inputs plus any residual unrecorded change plus assessor discretion, and never a point measurement of a single mechanism.

### 3.4 Scotland and the Netherlands, and what the four registers reveal about auditability

Neither Scotland nor the Netherlands enters the analysis, and each is a finding in its own right about what the open registers permit. The Scottish quarterly open extract retains one certificate per dwelling: across 1,500,351 rows over ten years, the One Scotland Gazetteer key yields 1,388,556 distinct values from 1,388,565 populated rows, so at most nine dwellings are repeated in the entire publication. Repeat pairs are structurally absent from what Scotland publishes. The Netherlands EP-Online register exposes no anonymous bulk route; every data endpoint of its public interface requires a personal API key, and the open derivative published by the national institute for public health is a current-label snapshot with no superseded labels [31], so it cannot support repeat pairs either.

Taken with the two analysis registers, this yields a four-way comparison that is, as far as our scan found, not reported anywhere in the literature. England and Wales retains superseded certificates under a stable dwelling identifier and is therefore auditable for reliability at zero additional cost. France retains superseded certificates in the administrative system but purges them from the open register, so its own replacement key resolves for none of them and an auditor must fall back on the address key, which is clean for houses and coarse for flats. Scotland publishes one certificate per dwelling and so destroys the repeat history in the act of publication. The Netherlands publishes no anonymous route at all. Auditability is therefore a publication-design choice, not a property of the instrument, and three of the four registers examined have made a choice that removes exactly the material an audit of their own instrument requires. The two-register scope of this paper is a consequence of that, not a design preference.

## 4 Method

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed in the analysis code before either attack was run: the short-interval, same-dwelling band-disagreement rate on within-method, characteristics-identical repeat pairs, per register, and its translation into statutory-threshold misclassification. Naming and attacking the statistic before defending it is what prevents a measurement of this kind from becoming a search over restrictions for the most favourable number.

For a set of $N$ pairs indexed by $p$, with letter bands $b_{p,1}$ and $b_{p,2}$ on the first and second certificate mapped to integers $1$ (A) to $7$ (G), the disagreement rate is

$$ d = \frac{1}{N} \sum_{p=1}^{N} \mathbf{1}\!\left[\, b_{p,1} \neq b_{p,2} \,\right] , $$

and the directional shares are

$$ s_A = \frac{1}{N} \sum_{p=1}^{N} \mathbf{1}\!\left[\, b_{p,2} < b_{p,1} \,\right], \qquad s_G = \frac{1}{N} \sum_{p=1}^{N} \mathbf{1}\!\left[\, b_{p,2} > b_{p,1} \,\right] , $$

the shares moving towards A (improvement) and towards G (worsening) respectively.

Because renovation can only improve a dwelling and cannot worsen it, no renovation can produce a move towards G, so the worsening share $s_G$ is, on its own and without further assumption, a renovation-proof lower bound on the instability of the label: that mass changes band for reasons that cannot be renovation. If, in addition, the noise component is assumed symmetric, an equal mass of upward moves is noise rather than renovation, and the symmetry-assumption noise floor is

$$ \phi = 2\, s_G . $$

The monotonicity argument behind this is not ours. Crawley and colleagues use it on the continuous rating score, fitting separate half-Gaussian scales to the upward and downward tails and taking the downward scale as the noise scale [7]. What is implemented here is the band-scale version of the same idea, computed per statutory boundary as well as whole-scale, and reported with the failure mode made explicit rather than assumed away.

We keep the two quantities distinct throughout. $s_G$ is the assumption-free renovation-proof floor, and $\phi = 2 s_G$ is the larger figure that holds only if the noise is symmetric. The symmetry assumption can fail, and in a specific direction: if re-assessment carries a regression-to-the-mean tendency, a systematic second-assessor generosity or a software-default drift, the upward and downward noise masses are unequal and $2 s_G$ no longer recovers total noise. It fails as a lower bound in particular if the short-interval disagreement is itself net-worsening rather than symmetric. The same-day pairs, a zero-elapsed-time control excluded from the headline, are net-worsening in both registers: in France 14.03 per cent move towards G against 0.88 per cent towards A on 218,618 pairs, and in England and Wales 27.99 per cent towards G against 3.91 per cent towards A on 137,915 pairs, a directional correction process rather than symmetric noise. Where any such directional worsening leaks into the 1-to-730-day pairs, $s_G$ is inflated by the leakage and $\phi = 2 s_G$ overstates, not understates, the symmetric-noise component; $\phi$ should then be read as a bound on total non-improving instability rather than on symmetric noise specifically. The assumption-free reading of $s_G$ is unaffected by this. The residual $d - \phi$ is the maximal asymmetric excess attributable to improvement, whether recorded or not.

### 4.2 Statutory-threshold flip shares

For a mandate boundary $\tau$ that partitions the seven bands into a passing set and a failing set, the flip share is the fraction of pairs whose mandate status changes between the two certificates,

$$ f_\tau = \frac{1}{N} \sum_{p=1}^{N} \mathbf{1}\!\left[\, \pi_\tau(b_{p,1}) \neq \pi_\tau(b_{p,2}) \,\right], $$

where $\pi_\tau(b) = 1$ if band $b$ passes boundary $\tau$ and $0$ otherwise. The directional logic of Section 4.1 applies at each boundary: because renovation cannot cause a downward crossing, twice the downward-crossing share at a boundary is a renovation-proof, noise-attributable lower bound on the flip at that boundary, distinct from the raw flip share $f_\tau$, which counts every crossing regardless of cause. We report both. The raw flip share is the share of no-recorded-change repeats whose legal status differs between the two certificates, the policy-relevant quantity whatever its cause; the noise-attributable floor is the smaller share that no renovation can explain.

In England and Wales the two boundaries are the proposed privately rented sector EPC C floor, which is at consultation stage and not enacted [2], and the in-force minimum-standard E floor [1]. In France the three boundaries are the loi Climat rental bans, G from 2025, F from 2028 and E from 2034 [3]. The recast Energy Performance of Buildings Directive is deliberately not translated into a flip share: its residential requirement is an average primary-energy-reduction trajectory rather than a fixed letter threshold [4], so no single band boundary corresponds to it. The rescaling and harmonisation of certificate scales that the recast directive requires member states to complete later this decade will itself move the band boundaries, which only sharpens the point that the boundary is where the measured noise matters.

### 4.3 Agreement beyond chance and marginal symmetry

Agreement beyond chance is Cohen's kappa,

$$ \kappa = \frac{p_o - p_e}{1 - p_e}, $$

where $p_o$ is the observed diagonal share of the seven-by-seven transition matrix and $p_e$ the diagonal share expected if the two certificates were independent draws from their marginals. Because the bands are ordinal and a one-band disagreement is less severe than a six-band disagreement, we also report weighted kappa,

$$ \kappa_w = 1 - \frac{\sum_{i,j} w_{ij}\, O_{ij}}{\sum_{i,j} w_{ij}\, E_{ij}}, $$

with linear weights $w_{ij} = |i-j| / (k-1)$ and quadratic weights $w_{ij} = (i-j)^2 / (k-1)^2$ for $k = 7$ bands, $O_{ij}$ the observed and $E_{ij}$ the expected counts. The unweighted coefficient asks whether the exact letter reproduces, the weighted coefficient asks whether it reproduces to within a forgiving distance, and the gap between them is where the mandate risk lives.

Because Cohen's kappa understates agreement when one band dominates the marginals, we report Gwet's AC1 alongside it,

$$ AC_1 = \frac{p_o - p_e^{\gamma}}{1 - p_e^{\gamma}}, \qquad p_e^{\gamma} = \frac{1}{k-1}\sum_{i=1}^{k} \pi_i (1 - \pi_i), $$

where $\pi_i$ is the mean of the two marginal probabilities of band $i$; its quadratic-weighted extension is AC2 [23]. The directional structure of the disagreement is tested formally with the Bowker test of symmetry on the seven-by-seven count matrix,

$$ \chi^2_B = \sum_{i<j} \frac{(O_{ij} - O_{ji})^2}{O_{ij} + O_{ji}}, $$

on $k(k-1)/2$ degrees of freedom, fewer where an off-diagonal pair is empty [32], and with the Stuart-Maxwell test of marginal homogeneity, a quadratic form in the vector of marginal band-share differences on $k-1$ degrees of freedom [33, 34]. Together they replace an eyeballed statement of directional drift with a test.

### 4.4 Inference and reweighting

Every rate carries a Wilson score 95 per cent interval [24], preferred over the normal approximation because the flip shares are rare events where the normal interval misbehaves near zero. With pair counts in the hundreds of thousands the intervals are tight, so the load-bearing uncertainty is specification rather than sampling; the restriction ladder and the reweighting, not the intervals, are the real uncertainty, and all of them are reported.

The selection attack reweights the pair population to the register band distribution by post-stratification. A pair with first-certificate stratum $c$ receives weight $w_c = R_c / P_c$, the register share of stratum $c$ divided by the pair-population share, and the reweighted disagreement rate is

$$ \hat d = \frac{\sum_p w_p \, \mathbf{1}\!\left[\, b_{p,1} \neq b_{p,2} \,\right]}{\sum_p w_p} . $$

Uncertainty on the reweighted rate is carried through the Kish effective sample size,

$$ n_{\text{eff}} = \frac{\left( \sum_p w_p \right)^2}{\sum_p w_p^2} , $$

on which the Wilson interval is then computed [25]. Strata are band alone, band by property or building type, and, for the combined least-favourable cut, band by property type after removing retrofit-programme recertifications.

### 4.5 The two pre-specified attacks

Two attacks were specified with the statistic, before either was run.

Attack one is unrecorded genuine renovation masquerading as noise. Works done between certificates without a register trace would inflate the disagreement rate and would be misread as instrument error. The defence is the characteristics-identical restriction: the raw short-interval rate must shed material disagreement once the recorded fabric, heating and geometry are held identical, or the measure is confounded. The restriction is applied as a ladder, from the raw rate through a within-method cut (same calculation era and report type in England and Wales, same side of the July 2024 small-dwelling adjustment in France), a coarse-geometry cut (built form, property type and floor area or surface), and finally the full-fabric cut that is the headline. The restriction cannot hold identical the calculation inputs the register does not publish. Common retrofit measures alter a matched description string and so are removed by the restriction: a wall-insulation, roof-insulation, glazing or main-heating change moves the corresponding informative description in England and Wales, and a change of habitable surface or heating carrier moves the French fields. Measures recorded only in unpublished inputs, such as secondary heating, low-energy lighting fraction, heating controls, thermal bridging, party-wall treatment or a change of wall U-value within the same descriptive category, are invisible to the string match and remain in the residual. Part of the surviving upward mass is therefore real improvement that the recorded fields do not capture, which is why the upper bound on assessor-and-input instability is the full restricted rate and the renovation-proof lower bound is $s_G$. Three further probes test the renovation reading on the English headline population: the transaction type recorded on the second certificate, the drift in the underlying efficiency score, and the gradient of disagreement with the interval between certificates, since genuine renovation should accumulate with elapsed time while assessor noise should not.

Attack two is selection into re-certification. Repeat certification is triggered by sale, rental and retrofit, so the pair population is not a random sample of the stock and its band composition differs from the register. The defence is the reweighting of Section 4.4, which post-stratifies the pair population to the register band distribution and reports the reweighted rate as the abstract's number. The estimand is explicitly the selected pair population, characterised rather than assumed representative; no claim is made about never-recertified stock.

Instrument-vintage changes are treated as a third, separate object rather than a confound removed silently. Pairs straddling a change of calculation method, the RdSAP 10 revision in England and Wales in force from mid-2025 [30] and the July 2024 small-dwelling adjustment in France, are held out of the headline and measured separately, so that the within-method headline never absorbs a method break and the method break is reported as a dated measurement in its own right.

### 4.6 Determinism

The pipeline is deterministic with a fixed seed of zero and no sampling anywhere; there is nothing stochastic to reproduce. The England and Wales build was re-run end to end and reproduced its results file identically apart from runtime, and the analysis scripts are pure functions of the two processed parquet files. Every raw French file carries a recorded sha256 digest.

## 5 Results

### 5.1 Finding 1: the headline, after both attacks weaken it

The attack outcome is weakened, not overturned, and we report the weakening before the survivor. Both pre-specified attacks have real teeth in both registers. In England and Wales the raw short-interval disagreement rate of 51.47 per cent on 1,763,705 pairs falls to 31.47 per cent once recorded characteristics are held identical, a relative fall of 38.9 per cent; the selection attack of Section 5.3 pulls it lower still, to a register-reweighted 26.24 per cent and, with retrofit-programme recertifications also removed, to 24.82 per cent (Wilson 24.59 to 25.05, Kish effective n 131,908). France falls further under the same restriction, from a raw 39.89 per cent on 294,539 pairs to 17.41 per cent pooled, a relative fall of 56.4 per cent, and reweighting barely moves it because the French pair population already tracks its register. Anyone reading the raw repeat-certificate disagreement in either register as a measure of instrument noise would overstate it by a factor of roughly two.

Table 2 reports the headline population, characteristics-identical and within-method, 1 to 730 days apart, with counts beside rates as the rare-event rule requires and Wilson 95 per cent intervals throughout.

Table 2. Headline same-dwelling band disagreement on characteristics-identical, within-method, short-interval repeat pairs. Towards A is the share moving to a better band (improvement), towards G the share moving to a worse band, 2+ bands the share moving by two or more letters.

| register | pairs | dwellings | disagree | 95% CI | towards A | towards G | 2+ bands |
|---|---:|---:|---:|---|---:|---:|---:|
| England and Wales | 207,217 | 198,119 | 31.47% | 31.27 to 31.67 | 27.99% | 3.48% | 3.55% |
| France, pooled (34 departments) | 117,624 | 91,136 | 17.41% | 17.20 to 17.63 | 14.15% | 3.26% | 3.31% |
| France, maison-only (clean key) | 31,831 | 27,486 | 23.43% | 22.97 to 23.90 | 18.58% | 4.84% | 3.81% |

Table 3 reports the statutory-threshold flip shares on the same pairs, the share whose mandate status changes between the two certificates with no recorded change to the dwelling.

Table 3. Statutory-threshold flip shares on the headline pairs, unweighted. The flip share is the fraction of pairs that cross the mandate boundary between the two certificates.

| register | threshold | flip share | 95% CI |
|---|---|---:|---|
| England and Wales | proposed PRS EPC C (2030) | 14.32% | 14.17 to 14.47 |
| England and Wales | MEES E (in force) | 3.92% | 3.83 to 4.00 |
| France, pooled | G ban (2025) | 1.58% | 1.51 to 1.65 |
| France, pooled | F ban (2028) | 4.42% | 4.30 to 4.54 |
| France, pooled | E ban (2034) | 6.76% | 6.62 to 6.91 |

What survives is large and renovation-proof. Under the characteristics-identical restriction the disagreement remains strongly asymmetric towards improvement, 27.99 per cent towards A against 3.48 per cent towards G in England and Wales and 14.15 against 3.26 in France. Since renovation cannot make a dwelling worse, the worsening share is on its own an assumption-free renovation-proof floor: 3.48 per cent of England and Wales pairs and 3.26 per cent of French pairs change band for reasons no renovation can explain. Under the further assumption that the noise component is symmetric, this doubles to $\phi = 2 \times 3.48 = 6.96$ per cent in England and Wales, 7.0 per cent to one decimal place, and $2 \times 3.26 = 6.52$ per cent in France. The finding is therefore not overturned: between a fifth and a third of characteristics-identical short-interval repeats change letter, a renovation-proof floor of at least 6.5 to 7.0 per cent do so for reasons that are not renovation, and roughly one in seven English pairs cross the proposed band-C boundary that landlords are to be legally bound by.

The lower French disagreement rate is not evidence that French certificates are more reliable. It is depressed by the French pair population being overwhelmingly very short interval, 82 per cent within ninety days, against a steep French interval gradient (Section 5.2), and by the appartement address key being coarser than the maison key (Section 5.5). On the clean single-house key the French rate is 23.43 per cent. The two registers' levels are not a reliability ranking and are not presented as one.

Under the standing least-favourable-cut rule, the numbers the abstract carries are, for England and Wales, a disagreement rate of at least 24.8 per cent (register-reweighted, retrofit-programme recertifications removed), an assumption-free renovation-proof floor of at least 3.5 per cent rising to at least 7.0 per cent under symmetric noise, and a proposed-EPC-C flip of at least 12.4 per cent reweighted against 14.3 per cent unweighted, of which about 2.3 per cent is the noise-attributable floor that no renovation can explain; and for France, a pooled disagreement rate of 17.4 per cent (register-reweighted 17.8 per cent), a clean maison-key rate of 23.4 per cent, an assumption-free floor of at least 3.3 per cent rising to 6.5 per cent under symmetric noise, and a G-ban flip of at least 1.4 per cent reweighted against 1.6 per cent unweighted. The French pooled unweighted rate of 17.41 per cent (17.20 to 17.63) and its reweighted counterpart of 17.81 per cent (17.58 to 18.04) have overlapping Wilson intervals and are not statistically distinguishable.

### 5.2 Finding 2: attack one, the renovation restriction ladder

The restriction ladder on short-interval pairs is reported in full as Table A2 in the appendix; each rung adds a constraint that a genuine-renovation reading predicts should remove disagreement. In England and Wales the raw rate of 51.47 per cent (n 1,763,705) falls only to 49.34 per cent under the coarse-geometry cut (n 526,281) but to 31.47 per cent under the full-fabric headline cut (n 207,217). In France the raw rate of 39.89 per cent (n 294,539) falls to 20.78 per cent under coarse geometry (n 131,645) and 17.41 per cent under the headline cut (n 117,624).

The two registers reduce differently, and the difference is diagnostic. In England and Wales, matching on coarse geometry barely moves the rate, from 50.59 to 49.34 per cent; it is matching on the recorded fabric and heating descriptions that removes the renovation signal, and it removes it asymmetrically, the towards-A share falling from 44.11 to 27.99 per cent while the towards-G share barely changes, from 5.24 to 3.48 per cent. In France the surface match does most of the work, cutting the rate from 37.47 to 20.78 per cent, consistent with French renovations that alter the recorded habitable surface. In both registers the restriction strips upward renovation moves rather than symmetric noise, which is what a valid characteristics restriction should do, and which is the empirical content of this paper's test of the identifying assumption used by the largest prior study [7]: their assumption that the downward tail is noise while the upward tail mixes noise with upgrades survives a per-dwelling restriction they stated could not be constructed.

Three further renovation probes on the English headline population support the reading and are reported in full in Table A4. First, 31.86 per cent of headline second certificates are lodged under a retrofit-programme transaction type, and removing them lowers the rate to 27.80 per cent on 141,204 pairs. Second, the underlying efficiency score drifts by a mean of only +3.4 points across headline pairs (median +1, tenth to ninetieth percentile -1 to +13), a small directional drift consistent with residual unrecorded improvement. Third, the English disagreement is nearly flat in the interval between certificates: 30.63 per cent at 1 to 90 days (n 145,731), 33.53 per cent at 91 to 365 days and 33.13 per cent at 366 to 730 days, the last two having overlapping Wilson intervals (33.12 to 33.95 and 32.29 to 33.98) and being not statistically distinguishable from one another. Most of the disagreement is therefore present within ninety days, where accumulated renovation is least able to account for it, rather than growing with elapsed time as genuine renovation would.

France instead shows a steep interval gradient, from 13.99 per cent at 1 to 90 days (n 96,887) to 32.37 per cent at 91 to 365 days and 37.42 per cent at 366 to 730 days. The very-short-interval bin is therefore the cleaner French noise estimate, the longer bins being inflated by renovation, and 82 per cent of French headline pairs fall in that short bin, which is why the pooled French rate is low. The contrast between a flat English gradient and a steep French one is itself informative: the same design applied to two registers does not return the same interval structure, and the French pooled figure should be read as a very-short-window estimate rather than as a two-year one.

### 5.3 Finding 3: attack two, selection into re-certification

The pair population over-represents the middle-to-poor bands relative to the register in England and Wales, exactly the segments that disagree most. Table 4 reports the first-certificate band composition of the pairs against the register in each country.

Table 4. First-certificate band composition, headline pairs against the full register, selected bands. The pair population is not a random sample of the register.

| band | E&W pairs | E&W register | France pairs | France register |
|---|---:|---:|---:|---:|
| C | 20.1% | 33.4% | 43.6% | 38.1% |
| D | 41.1% | 37.0% | 24.0% | 29.6% |
| E | 21.7% | 12.5% | 13.0% | 14.0% |
| F | 6.4% | 2.9% | 7.2% | 5.7% |

Reweighting the English pairs to the register band distribution lowers the disagreement rate to 26.24 per cent (Kish effective n 176,878, Wilson 26.04 to 26.45); reweighting to band by property type gives 25.95 per cent. The combined least-favourable defensible cut, register-reweighted and with retrofit-programme recertifications removed, gives a disagreement rate of 24.82 per cent (24.59 to 25.05), a proposed-EPC-C flip of 12.44 per cent (12.27 to 12.62) and a MEES-E flip of 2.09 per cent. France, whose pair population already tracks the register closely, barely moves under reweighting to band by building type, to 17.81 per cent (17.58 to 18.04), with reweighted rental-ban flips of G 1.38 per cent, F 3.62 per cent and E 6.96 per cent. The full reweighting variants and their Kish effective sample sizes are in Table A5, and the register mass covered by every scheme is complete, so no stratum is dropped for want of register support. Selection biases the English raw pair rate upward, as the attack anticipated, and the abstract carries the reweighted number in each register.

### 5.4 Finding 4: reliable to a band, decisive at the boundary

The reliability verdict on the exact letter is the unweighted Cohen kappa, which is moderate in England and Wales (0.574) and substantial in France (0.757); the label does not reproduce its exact letter as cleanly as its statutory use assumes. Weighted agreement is higher (linearly weighted 0.706 and 0.830, quadratically weighted 0.822 and 0.891) because most disagreements are a single band, but the Landis and Koch adjectival reading attaches to the unweighted coefficient only and is not carried onto the weighted figures, whose magnitude is a descriptive foil. Gwet's prevalence-robust coefficient is materially higher than Cohen's kappa (AC1 0.641 against 0.574 in England and Wales, 0.802 against 0.757 in France), which shows that part of the moderate unweighted kappa is a prevalence artefact of the D-dominated marginals rather than genuine unreliability; the quadratic-weighted AC2 is 0.963 and 0.975. Table 5 reports the coefficients with the near-diagonal structure of the transition matrix.

Table 5. Agreement beyond chance on the headline pairs, with the near-diagonal structure of the transition matrix. Cohen kappa is the unweighted coefficient and carries the Landis-Koch reading; linear and quadratic weighted kappa give partial credit to near-misses; Gwet AC1 and quadratic AC2 are the prevalence-robust coefficients. Diagonal is the share of pairs that agree exactly; one band and 2+ bands are the shares differing by exactly one and by two or more letters.

| register | Cohen kappa | linear-weighted | quadratic-weighted | Gwet AC1 | Gwet AC2 (quad) | diagonal | one band | 2+ bands |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| England and Wales | 0.574 | 0.706 | 0.822 | 0.641 | 0.963 | 68.5% | 27.9% | 3.6% |
| France, pooled | 0.757 | 0.830 | 0.891 | 0.802 | 0.975 | 82.6% | 14.1% | 3.3% |
| France, maison-only | 0.706 | 0.816 | 0.895 | 0.730 | 0.960 | 76.6% | 19.6% | 3.8% |

The substantive reading is unchanged, and if anything strengthened by the prevalence adjustment: chance-corrected agreement is high on the ordered scale precisely because almost all disagreement is a single band, and a single-band wobble is exactly what crosses a statutory line. The disagreement is also directional, and this is now tested rather than eyeballed. Both the Bowker test of symmetry (chi-square 39,938.0 on 20 degrees of freedom in England and Wales, 8,469.2 on 20 in France) and the Stuart-Maxwell test of marginal homogeneity (38,048.9 on 6 degrees of freedom in England and Wales, 7,773.9 on 6 in France) reject at p below 1e-300 on both headline matrices: the second certificate is systematically better-banded than the first. The Bowker degrees of freedom are 20 rather than 21 because the A-to-G off-diagonal pair is empty in both headline matrices and contributes nothing. The transition matrix, the released artefact, shows the drift crossing the very boundary the mandate uses. In England and Wales 21,971 headline pairs move from D up to C against only 2,281 moving from C down to D, a 9.6 to 1 asymmetry straddling the proposed band-C line (Figure 1, panel A).

![Figure 1](../figures/Figure_1_transition.png)

Figure 1. England and Wales band test-retest error concentrates on the near diagonal, but the residual noise lands on statutory mandate boundaries. Panel A: the row-normalised seven-by-seven band-transition matrix for the 207,217 characteristics-identical, within-method, short-interval (1 to 730 day) England and Wales repeat pairs; each cell is the percentage of that first-certificate-band row landing in each second-certificate band, colour encodes the row share, and the dashed lines mark the proposed EPC C mandate boundary. Of the pairs, 68.5 per cent lie on the diagonal (agree exactly), 27.9 per cent are one band off and 3.6 per cent are two or more bands off; 21,971 pairs improve from D into C against 2,281 dropping from C to D, a 9.6 to 1 asymmetry across the band-C line. Panel B: the register-reweighted, least-favourable share of pairs whose mandate status flips across each statutory boundary (bars), with Wilson 95 per cent intervals (whiskers); the England and Wales band-C flip is 12.4 per cent and the MEES E flip 2.1 per cent, and the French rental-ban flips run from 1.4 per cent at G to 7.0 per cent at E, against all-disagreement backdrops of 24.8 per cent (England and Wales) and 17.8 per cent (France, dashed lines). All values are computed by the deterministic pipeline from the released transition matrices.

The mandate-relevant twin of the whole-scale floor is the boundary-specific noise floor, twice the downward-crossing share at each statutory line, which no renovation can explain. Table 6 reports it against the raw flip share at each boundary. At the proposed England and Wales band-C line the raw flip is 14.32 per cent, but 91.9 per cent of the crossings are upward, so the noise-attributable floor is 2.32 per cent (Wilson 2.23 to 2.42); the same split holds at every boundary in both registers, with 86 to 92 per cent of crossings upward. The gap between the raw flip and the noise floor is the directional, renovation-like component, and Section 6.2 addresses the alternative reading of it. On the raw 1-to-730-day England and Wales population, before the characteristics-identical restriction, the band-C raw flip is 23.97 per cent with a 10.38 per cent boundary noise floor, so the restriction removes crossings asymmetrically at the boundary as well as whole-scale.

Table 6. Boundary-specific flip shares on the headline pairs. The raw flip share counts every crossing; the noise-attributable floor is twice the downward-crossing share, the part that no renovation can explain, with a Wilson 95 per cent interval. The upward column is the percentage of all crossings at that boundary that are improvements.

| register / threshold | raw flip share | upward % of crossings | noise-attributable floor (2 x down) | floor 95% CI |
|---|---:|---:|---:|---|
| England and Wales, proposed PRS EPC C (2030) | 14.32% | 91.9% | 2.32% (down 2,406 of 207,217) | 2.23 to 2.42 |
| England and Wales, MEES E (in force) | 3.92% | 88.4% | 0.91% (down 941) | 0.85 to 0.97 |
| France, G ban (2025) | 1.57% | 86.2% | 0.43% (down 255) | 0.38 to 0.49 |
| France, F ban (2028) | 4.42% | 89.2% | 0.95% (down 559) | 0.87 to 1.03 |
| France, E ban (2034) | 6.76% | 86.6% | 1.82% (down 1,070) | 1.71 to 1.93 |

The full seven-by-seven count matrices for both registers are reported in the appendix and released with the results.

### 5.5 Finding 5: the France leg, key quality and same-day pairs

France yields 555,551 consecutive same-key pairs, 281,435 maison and 274,116 appartement. The maison key, where one BAN address is one house, is clean and gives the defensible French rate: 31,831 characteristics-identical short-interval maison pairs disagree at 23.43 per cent (Wilson 22.97 to 23.90), higher than the pooled 17.41 per cent because the appartement key, BAN plus normalised dwelling-level address supplement, is coarser and pairs 85,793 flats at 15.18 per cent. The 10,181 appartement pairs whose recorded floor numbers conflict are excluded as key conflicts; the residual appartement rate remains a lower bound depressed by any same-address over-merging, so the maison-only rate is the clean French leg and the pooled rate is reported as a floor. The maison leg also carries higher statutory exposure than the pooled figure suggests: on the maison key the G-ban flip is 3.01 per cent, the F-ban flip 7.25 per cent and the E-ban flip 9.11 per cent.

Same-day pairs, 218,618 of them, disagree at 14.90 per cent and are directionally the mirror of the short-interval band, 14.03 per cent towards G against 0.88 per cent towards A, consistent with same-day pairs being corrections or replacements at one address rather than re-assessments. They are characterised but never enter the headline, which requires a gap of at least one day. The English same-day pairs behave the same way, 27.99 per cent towards G against 3.91 per cent towards A on 137,915 pairs, which is the direct evidence behind the caveat on $\phi$ in Section 4.1. The July 2024 small-dwelling adjustment is dated and held out of the headline: pairs straddling it disagree at 34.84 per cent (n 10,274, 30.2 per cent towards A), reported separately in Section 5.6.

Because the open England and Wales register carries no assessor or scheme identifier, we could not add the symmetric analogue of the French appartement key-quality exclusion, a guard that drops same-UPRN pairs with an implausible lifetime certificate count or conflicting core geometry beyond the fabric fields. The absence of that guard is recorded as a limitation, and its likely direction, removing spurious same-address merges, would if anything lower the English rate rather than raise it.

### 5.6 Finding 6: instrument changes are a larger disruptor than the assessor

Method-vintage transitions are held out of the headline and measured separately, never pooled. In England and Wales, a characteristics-identical short-interval pair whose second certificate falls under the new RdSAP 10 methodology, in force from mid-2025 [30], disagrees at 50.59 per cent (n 1,441, 43.4 per cent towards A, 7.2 per cent towards G), against 31.44 per cent for all other cross-era characteristics-identical pairs (n 14,812) and 31.47 per cent within method; its band-C flip share is 33.24 per cent. The 2025 method switch alone therefore moves the label more than within-method assessor-and-input noise does, which is why the within-method restriction is load-bearing rather than cosmetic. France shows the same pattern: pairs straddling the July 2024 small-dwelling adjustment disagree at 34.84 per cent (n 10,274) against 17.41 per cent within method. Instrument changes are treated as dated objects of study in both registers rather than silently pooled into the headline. A reader who wants the disagreement including method changes can add these rows; our position is that a change of calculation method is a change to the instrument and must be reported as such.

A pre-registered check on the assessor decomposition returned a data limitation rather than a result. The published England and Wales bulk register carries no assessor, inspector or scheme identifier among its 93 columns, and the French dpe03existant open schema carries none either among its 230 fields, only the date of the diagnostician's site visit. The assessor-versus-dwelling variance decomposition the design had hoped to run is therefore not identified from open data in either register, and is recorded as a documented limitation rather than attempted. The residual disagreement is accordingly composite, reflecting assessor discretion, unpublished calculation inputs and any residual unrecorded change together, and is reported as a bounded quantity, not as assessor noise alone.

### 5.7 Robustness to the restriction definition

The headline does not depend on the precise boundaries of the restriction. Under a tolerant fabric match that permits minor description differences the England and Wales rate is 31.77 per cent on 265,674 pairs against the strict headline of 31.47 per cent on 207,217; restricting the interval to one year rather than two gives 31.37 per cent on 195,242 pairs, whose Wilson interval (31.16 to 31.57) overlaps the headline interval (31.27 to 31.67), so the headline and the one-year variant are not statistically distinguishable. The proposed band-C flip runs from 14.04 to 14.35 per cent across these variants. The within-method restriction itself moves the raw rate by less than one point, from 51.47 to 50.59 per cent, so the headline reduction is driven by the fabric match rather than by the method partition or the exact era boundaries; the era boundaries are assigned by lodgement date at the approximate in-force dates of the successive reduced-data procedure revisions [30], and pinning them against the convention documents does not change the headline. Table A3 reports the variants in full.

## 6 Discussion

### 6.1 Mandate-boundary noise

The policy-relevant object is the flip share, and it must be read at two levels. The raw flip share is the share of characteristics-identical, no-recorded-change repeat pairs whose legal mandate status differs between the two certificates, whatever the cause; at the proposed England and Wales band-C boundary it is 12.4 per cent register-reweighted and 14.3 per cent unweighted. The noise-attributable floor, twice the downward-crossing share, is the part no renovation can explain; at the same boundary it is about 2.3 per cent. Both are per-reassessment shares on the selected repeat-pair population, not shares of the national stock: they say that of two certificates on a dwelling with no recorded change, this fraction disagree on the dwelling's mandate status, not that this fraction of all dwellings is misclassified. The stock-wide reclassification exposure is a separate quantity and is not computed here.

Read either way, the measured noise is largest where the newest and most consequential mandate would sit. Weighted agreement on the label is high because most disagreements are a single band, but the statutory boundaries are drawn between adjacent bands, and the drift across them is directional: roughly ten dwellings move from D up to C for every one moving from C down to D. The proposed band-C rental standard would therefore award or withhold the legal right to let on a determination that changes for about one in eight otherwise identical re-assessments, of which a smaller renovation-proof core changes for reasons that cannot be improvement at all. The French rental bans are less exposed at the boundary that currently binds, at least 1.4 per cent flipping the G ban, but exposure rises as the bans descend the scale, to 7.0 per cent reweighted at the E boundary that binds from 2034, and to 9.1 per cent unweighted on the clean single-house key at that boundary. Because the recast directive requires member states to rescale their certificate scales later this decade [4], the boundaries themselves will move, and the general point, that the measured noise concentrates at whatever line the mandate draws, will outlast the specific thresholds tested here.

This is also where the relationship to the largest prior result should be stated plainly rather than in a novelty register. Crawley and colleagues reported that 15 per cent of band D dwellings may achieve a C by chance and that 24 per cent of band D homes are rated band C, framed against the letting bans [7]. The present study's unweighted band-C flip of 14.3 per cent on characteristics-identical short-interval pairs, falling to 12.4 per cent once the pair population is reweighted to the register, is the same phenomenon measured under a tighter restriction and a selection correction, and it lands in the same region. Agreement between two designs with different identifying assumptions is a stronger basis for policy than either alone, and that, rather than priority, is the useful reading.

### 6.2 The bunching alternative

The directional structure of the crossings admits a second explanation that the paper cannot rule out and should not pretend to. Collins and Curtis document bunching of certificates on the favourable side of band thresholds in the Irish register, present after retrofit but not before, and note that threshold-targeted retrofit and assessor input manipulation cannot be separated with certificate data alone [16]; Crawley and colleagues observed a step change at the E to D boundary in England and Wales and offered the same possible reading [7]. If owners or assessors target the mandate line, the 86 to 92 per cent upward share of boundary crossings measured here is threshold-targeted behaviour rather than renovation plus noise.

Three things can be said against and around it. First, the English interval gradient is near-flat, 30.63 per cent at 1 to 90 days against 33.13 per cent at 366 to 730 days, so most of the disagreement is present within ninety days, a window in which threshold-targeted physical works are least plausible. Second, the characteristics-identical restriction removes any threshold-targeted retrofit that changes a published fabric or heating description, which covers the common insulation, glazing and heating measures; what it cannot remove is targeting that operates through unpublished inputs or assessor discretion. Third, and most important for the paper's load-bearing quantity, threshold-targeted behaviour would inflate upward crossings and suppress downward ones, so under the bunching reading the downward-crossing share, and therefore the boundary noise floor, remains a lower bound and is if anything conservative. What the bunching reading genuinely changes is the interpretation of the large upward mass, which this paper already declines to attribute to renovation alone, and it strengthens rather than weakens the policy conclusion: a threshold that invites targeting and sits on a noisy instrument is exposed twice over.

### 6.3 Green-mortgage and disclosure conditioning

Energy-efficient mortgage products and the portfolio-disclosure frameworks that reference the certificate condition financial outcomes on the letter band [5], and the band is capitalised into transaction prices [35]. A product that prices or gates lending at the band-C line inherits the full flip share at that boundary: a borrower's eligibility can turn on which of two competent assessments the lender happens to hold, with no change to the dwelling, at the 12.4 per cent register-reweighted band-C flip measured here. The same directional asymmetry that helps the borrower on re-assessment, since improvement dominates, is itself partly instrument noise, so a green-labelled book is measured with a persistent, one-directional error. This is a measurement caution for triggers built on the raw letter rather than on a change in the letter observed against the dwelling's own history; we do not attempt to price it.

### 6.4 Register design

The four registers examined differ in a way that is itself a finding, and the recommendation follows directly from it. A register that keeps superseded certificates under a stable dwelling identifier, as England and Wales does, is auditable for reliability at zero additional cost, by anyone, at any time. A register that purges replaced certificates from its open publication, as France does, forces an auditor onto an address key that is clean for houses and coarse for flats, and loses the ability to audit flats well. A register that publishes one certificate per dwelling, as Scotland does, destroys the repeat history in the act of publication. A register with no anonymous route, as in the Netherlands, cannot be audited from outside at all. We recommend that national registers retain superseded certificates under a stable dwelling identifier in their open publication, and that they publish an assessor or scheme identifier. The absence of the latter in both live registers is precisely what prevents the assessor-versus-dwelling decomposition that would separate assessor discretion from unpublished-input variation, and it is the single change that would most improve what an audit of this kind can establish. The French audit's recommendation of a more rigorous control regime before the end of 2026 [10] would be considerably cheaper to implement, and to verify, on a register that retained its own superseded certificates.

### 6.5 What the measurement does and does not establish

The paper measures the reproducibility of the letter and bounds the part of the non-reproducibility that cannot be renovation. It does not measure whether either certificate is correct, because it has no external benchmark of the true label, and it makes no claim about metered consumption or about any causal effect. The government accuracy programme that compares modelled against monitored energy use answers the first question [18] and this design deliberately does not.

Five limitations bound the reading. First, priority: the repeat-certificate design at census scale, the monotonicity identification and the D-to-C threshold translation are all present in the prior literature for England and Wales [7], and the English leg of this paper is best read as a restriction-based audit of that work rather than as a new discovery; the France leg is where the measurement is new. Second, the estimand is the selected repeat-pair population; reweighting corrects its band composition against the register but cannot speak for never-recertified stock. Third, the residual after the restriction is composite, reflecting unpublished calculation inputs, any residual unrecorded change and assessor discretion together, with no assessor identifier available to separate them, so it is reported as a bounded quantity with $s_G$ as the renovation-proof lower bound and the full restricted rate as the upper bound on assessor-and-input instability. Fourth, the two registers are not equivalent: France publishes fewer characteristics, its restriction is weaker, its pair population is dominated by very short intervals, and its address key is coarse for flats, so the cross-register object we treat as robust is the within-register logic, a large raw rate falling under the restriction with a directional residual, not the exact level. Fifth, the symmetry assumption behind $\phi = 2 s_G$ can fail in the direction described in Section 4.1, in which case $\phi$ bounds total non-improving instability rather than symmetric noise; the assumption-free floor $s_G$ is unaffected.

## 7 Conclusion

The energy label is the output of a measurement instrument, and it has a measurable test-retest error. On 207,217 characteristics-identical, within-method, short-interval repeat certificate pairs in England and Wales, and 117,624 in France, the letter band changes with no recorded change to the dwelling in 31.5 per cent of English and 17.4 per cent of French cases, 23.4 per cent on the clean French single-house key. Two pre-specified attacks, unrecorded renovation and selection into re-certification, weaken these substantially, from a raw 51.5 per cent in England and Wales and 39.9 per cent in France to a register-reweighted, retrofit-stripped 24.8 per cent and a pooled 17.4 per cent, but they do not overturn them. Because the surviving disagreement is strongly directional towards improvement, and renovation cannot make a dwelling worse, the downward share alone is an assumption-free renovation-proof floor of at least 3.5 per cent in England and Wales and 3.3 per cent in France, rising to at least 7.0 and 6.5 per cent under an assumption of symmetric noise. Chance-corrected agreement on the exact letter is moderate (unweighted Cohen kappa 0.574 and 0.757) though high once one-band near-misses are forgiven (quadratic kappa 0.82 and 0.89), because most disagreements are a single band. The statutory boundaries sit between adjacent bands, so 12.4 to 14.3 per cent of these no-recorded-change English pairs differ in mandate status across the proposed band-C line, of which about 2.3 per cent flip for reasons no renovation can explain, and 1.4 to 6.8 per cent of French pairs flip a rental-ban line.

The measurement is a two-register audit and its claims are correspondingly narrow. For England and Wales it is a restriction-based and selection-corrected audit of an existing census-scale result, and it broadly agrees with it. For France it is the first register-scale test-retest measurement of the DPE, on the register the French state publishes and a year after the French state auditor named the reliability problem without measuring it. Across the two it is the first reliability measurement built from the repeat certificates the national registers themselves publish in more than one country, and it comes with a comparison of what four national registers retain: England and Wales can audit itself at no cost, France purges the linkage, Scotland publishes no repeats, and the Netherlands publishes no anonymous route. The label, on which the English minimum standard, the French loi Climat rental bans, the recast directive's trajectories and every green-mortgage product now depend, is not a clean property of the dwelling. Statutory thresholds sit on a noisy instrument, and every number in this paper is assembled from published register data with recorded checksums, so any of them can be recomputed.

## References

[1] The Energy Efficiency (Private Rented Property) (England and Wales) Regulations 2015, SI 2015/962. UK Statutory Instruments. https://www.legislation.gov.uk/uksi/2015/962

[2] Department for Energy Security and Net Zero (2025). Improving the energy performance of privately rented homes: 2025 update (consultation and government response). GOV.UK. https://www.gov.uk/government/consultations/improving-the-energy-performance-of-privately-rented-homes-2025-update

[3] République Française (2021). LOI n° 2021-1104 du 22 août 2021 portant lutte contre le dérèglement climatique et renforcement de la résilience face à ses effets. JORF n°0196 du 24 août 2021. https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000043956924

[4] Directive (EU) 2024/1275 of the European Parliament and of the Council of 24 April 2024 on the energy performance of buildings (recast). Official Journal of the European Union, L series, 2024/1275, 8 May 2024. http://data.europa.eu/eli/dir/2024/1275/oj

[5] European Mortgage Federation and European Covered Bond Council (2023). Energy Efficient Mortgages Initiative (EEMI). Brussels. https://energyefficientmortgages.eu

[6] Hardy, A., and Glew, D. (2019). An analysis of errors in the Energy Performance Certificate database. Energy Policy, 129, 1168-1178. DOI 10.1016/j.enpol.2019.03.022.

[7] Crawley, J., Biddulph, P., Northrop, P. J., Wingfield, J., Oreszczyn, T., and Elwell, C. (2019). Quantifying the Measurement Error on England and Wales EPC Ratings. Energies, 12(18), 3523. DOI 10.3390/en12183523.

[8] Jenkins, D., Simpson, S., and Peacock, A. (2017). Investigating the consistency and quality of EPC ratings and assessments. Energy, 138, 480-489. DOI 10.1016/j.energy.2017.07.105.

[9] UFC-Que Choisir (2022). Diagnostics de performance énergétique: du grand n'importe quoi, encore et toujours (enquête sur la fiabilité des étiquettes). Union Fédérale des Consommateurs Que Choisir, Paris. https://www.quechoisir.org

[10] Cour des comptes (2025). La mise en œuvre du diagnostic de performance énergétique. Paris, published 3 June 2025. https://www.ccomptes.fr/fr/publications/la-mise-en-oeuvre-du-diagnostic-de-performance-energetique

[11] crossCERT (2021-2024). Cross Assessment of Energy Certificates in Europe (Horizon 2020 project, Grant Agreement 101033778), Deliverable D2.4, EPC cross-testing procedure, and Deliverable D3.5, Sensitivity analysis of chosen input parameters on EPC outputs. https://www.crosscert.eu/our-solutions/deliverables

[12] Semple, S., and Jenkins, D. (2020). Variation of energy performance certificate assessments in the European Union. Energy Policy, 137, 111127. DOI 10.1016/j.enpol.2019.111127. (Available online 2019; volume dated 2020.)

[13] Yuan, M., and Choudhary, R. (2023). Energy Performance Certificate renewal: an analysis of reliability of simple non-domestic buildings' EPC ratings and pragmatic improving strategies in the UK. Energy Policy, 178, 113581. DOI 10.1016/j.enpol.2023.113581.

[14] Heidenthaler, D., Leeb, M., and Löffler, G. (2025). Bridging the renovation data gap: a novel method for estimating renovation activity and rates from energy performance certificates. Energy and Buildings, 353, 116892. DOI 10.1016/j.enbuild.2025.116892.

[15] Schaffer, M., Marszal-Pomianowska, A., Wittchen, K. B., Kragh, J., Pomianowski, M. Z., and Provera, A. (2026). Assessing Energy Performance Certificate data over time: evidence from Denmark. Lecture Notes in Civil Engineering (CLIMA 2025 proceedings), 1161-1170. DOI 10.1007/978-3-032-06810-1_116.

[16] Collins, M., and Curtis, J. (2018). Bunching of residential building energy performance certificates at threshold values. Applied Energy, 211, 662-676. DOI 10.1016/j.apenergy.2017.11.077.

[17] Organ, S. (2020). Minimum energy efficiency: is the energy performance certificate a suitable foundation? International Journal of Building Pathology and Adaptation, 39(4), 581-601. DOI 10.1108/IJBPA-03-2020-0016.

[18] Department for Energy Security and Net Zero (2026). Energy Performance Certificate (EPC) accuracy research. GOV.UK, published 26 May 2026, 218 pp. https://www.gov.uk/government/publications/energy-performance-certificate-epc-accuracy-research

[19] Cozza, S., Chambers, J., Deb, C., Scartezzini, J.-L., Schlüter, A., and Patel, M. K. (2020). Do energy performance certificates allow reliable predictions of actual energy consumption and savings? Learning from the Swiss national database. Energy and Buildings, 224, 110235. DOI 10.1016/j.enbuild.2020.110235.

[20] Cohen, J. (1960). A coefficient of agreement for nominal scales. Educational and Psychological Measurement, 20(1), 37-46. DOI 10.1177/001316446002000104.

[21] Cohen, J. (1968). Weighted kappa: nominal scale agreement with provision for scaled disagreement or partial credit. Psychological Bulletin, 70(4), 213-220. DOI 10.1037/h0026256.

[22] Landis, J. R., and Koch, G. G. (1977). The measurement of observer agreement for categorical data. Biometrics, 33(1), 159-174. DOI 10.2307/2529310.

[23] Gwet, K. L. (2008). Computing inter-rater reliability and its variance in the presence of high agreement. British Journal of Mathematical and Statistical Psychology, 61(1), 29-48. DOI 10.1348/000711006X126600.

[24] Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association, 22(158), 209-212. DOI 10.1080/01621459.1927.10502953.

[25] Kish, L. (1965). Survey Sampling. John Wiley and Sons, New York.

[26] Ministry of Housing, Communities and Local Government (2026). Energy Performance of Buildings Data: England and Wales. Domestic certificates 2012 to 2026. Open Government Licence. https://get-energy-performance-data.communities.gov.uk/

[27] Agence de l'Environnement et de la Maîtrise de l'Énergie (2026). DPE logements existants (depuis juillet 2021), dataset dpe03existant. data.ademe.fr, Licence Ouverte / Etalab 2.0. https://data.ademe.fr/datasets/dpe03existant

[28] Scottish Government (2026). Domestic Energy Performance Certificates, quarterly extracts. statistics.gov.scot, Open Government Licence. https://statistics.gov.scot/data/domestic-energy-performance-certificates

[29] Rijksdienst voor Ondernemend Nederland (2026). EP-Online: het landelijke register voor energielabels en energieprestaties. https://www.ep-online.nl

[30] Building Research Establishment (2024-2025). RdSAP: Conventions (v11.4) for RdSAP 9.92, 9.93 and 9.94 (applicable from 1 July 2024) and RdSAP10 Specification (9 June 2025). On behalf of the government. https://bregroup.com/documents/d/bre-group/rdsap-conventions-11_4-from-01-jul-2024- ; https://bregroup.com/documents/d/bre-group/rdsap-10-specification-10-06-2025

[31] Rijksinstituut voor Volksgezondheid en Milieu (2025). Energielabels van woningen, dataset energielabels 2025. data.rivm.nl. https://data.rivm.nl/data/alo/energielabels_2025.zip

[32] Bowker, A. H. (1948). A test for symmetry in contingency tables. Journal of the American Statistical Association, 43(244), 572-574. DOI 10.1080/01621459.1948.10483284.

[33] Stuart, A. (1955). A test for homogeneity of the marginal distributions in a two-way classification. Biometrika, 42(3-4), 412-416. DOI 10.1093/biomet/42.3-4.412.

[34] Maxwell, A. E. (1970). Comparing the classification of subjects by two independent judges. British Journal of Psychiatry, 116(535), 651-655. DOI 10.1192/bjp.116.535.651.

[35] Fuerst, F., McAllister, P., Nanda, A., and Wyatt, P. (2015). Does energy efficiency matter to home-buyers? An investigation of EPC ratings and transaction prices in England. Energy Economics, 48, 145-156. DOI 10.1016/j.eneco.2014.12.012.

## Appendix

### Appendix A. The full transition matrices

The released artefact is the pair of seven-by-seven band-transition count matrices, one per register, on the headline characteristics-identical population, held in the results file. Rows are the first-certificate band and columns the second, A to G. Table A1 reports the England and Wales headline matrix in full; the French pooled and maison-only matrices are held in the results file in the same form. The directional asymmetry across the proposed band-C boundary is visible directly in the D and C rows: 21,971 pairs move D to C against 2,281 moving C to D.

Table A1. England and Wales headline transition matrix, characteristics-identical within-method short-interval pairs, n 207,217. Rows first certificate, columns second certificate.

| from \ to | A | B | C | D | E | F | G |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 719 | 187 | 27 | 6 | 1 | 0 | 0 |
| B | 967 | 16,502 | 666 | 44 | 3 | 0 | 0 |
| C | 453 | 3,509 | 35,238 | 2,281 | 66 | 4 | 1 |
| D | 240 | 2,992 | 21,971 | 57,036 | 2,817 | 76 | 1 |
| E | 22 | 104 | 1,812 | 18,217 | 23,974 | 843 | 16 |
| F | 2 | 10 | 89 | 1,115 | 5,681 | 6,150 | 167 |
| G | 0 | 8 | 22 | 69 | 180 | 542 | 2,387 |

### Appendix B. The restriction ladder

Table A2 reports the characteristics-identical restriction ladder on short-interval (1 to 730 day) pairs, the disagreement rate and pair count at each rung. Within-method is same calculation era and report type in England and Wales, same side of the July 2024 adjustment in France. Coarse geometry adds built form, property type and floor area or surface; full fabric adds the heating and, in England and Wales, the walls, roof and windows descriptions.

Table A2. The characteristics-identical restriction ladder, short-interval pairs.

| rung | E&W n | E&W disagree | France n | France disagree |
|---|---:|---:|---:|---:|
| raw, 1 to 730 days | 1,763,705 | 51.47% | 294,539 | 39.89% |
| + within-method | 1,441,662 | 50.59% | 252,246 | 37.47% |
| + coarse geometry | 526,281 | 49.34% | 131,645 | 20.78% |
| + full fabric (headline) | 207,217 | 31.47% | 117,624 | 17.41% |

### Appendix C. Robustness to the restriction definition

Table A3 reports the England and Wales headline under alternative definitions of the characteristics match and the interval. Fabric-strict is the headline; fabric-tolerant permits minor description differences; the one-year row restricts the interval to 365 days.

Table A3. Robustness of the England and Wales headline to the restriction definition.

| specification | pairs | disagree | 95% CI | PRS C flip |
|---|---:|---:|---|---:|
| headline (2 years, within-method, fabric-strict) | 207,217 | 31.47% | 31.27 to 31.67 | 14.32% |
| fabric-tolerant | 265,674 | 31.77% | 31.59 to 31.94 | 14.35% |
| one-year interval | 195,242 | 31.37% | 31.16 to 31.57 | 14.04% |

### Appendix D. The renovation probes in full

Table A4 reports the three renovation probes on the England and Wales headline population, with the France interval gradient for comparison. Retrofit-programme transaction types are Green Deal, ECO, RHI, FiT, grant and stock-condition; the score is the underlying efficiency score.

Table A4. Renovation probes on the England and Wales headline population, with the France interval gradient for comparison.

| probe | value |
|---|---|
| share of second certificates under a retrofit-programme type | 31.86% |
| rate excluding retrofit-programme types (n 141,204) | 27.80% |
| rate, rental-only second certificates (n 46,855) | 23.22% |
| rate, marketed-sale-only second certificates (n 26,616) | 31.89% |
| score drift, mean signed (median; p10, p90) | +3.4 (+1; -1, +13) |
| E&W interval gradient, 1 to 90 / 91 to 365 / 366 to 730 days | 30.63% / 33.53% / 33.13% |
| France interval gradient, 1 to 90 / 91 to 365 / 366 to 730 days | 13.99% / 32.37% / 37.42% |

### Appendix E. Selection reweighting reference

Table A5 reports the selection reweighting variants and their Kish effective sample sizes. The reweighted rate post-stratifies the pair population to the register distribution; the Kish effective n carries the Wilson interval. The register mass covered by the reweighting is complete in every scheme, so no stratum is dropped for want of register support.

Table A5. Selection reweighting variants.

| register | scheme | reweighted disagree | Kish n | 95% CI |
|---|---|---:|---:|---|
| England and Wales | band | 26.24% | 176,878 | 26.04 to 26.45 |
| England and Wales | band by property type | 25.95% | 174,786 | 25.74 to 26.15 |
| England and Wales | band by property type, excluding retrofit (least favourable) | 24.82% | 131,908 | 24.59 to 25.05 |
| France | band | 17.53% | 114,716 | 17.31 to 17.75 |
| France | band by building type (least favourable) | 17.81% | 105,912 | 17.58 to 18.04 |

### Appendix F. Raw and same-day comparators

Table A6 records the raw and same-day comparators held out of the headline in both registers, for completeness. The same-day pairs are net-worsening in both registers, consistent with corrections and replacements at one address rather than re-assessments, and are excluded from the headline, which requires a gap of at least one day.

Table A6. Raw and same-day comparators, both registers.

| register | population | pairs | disagree | towards A | towards G |
|---|---|---:|---:|---:|---:|
| England and Wales | raw, 1 to 730 days | 1,763,705 | 51.47% | 37.76% | 13.71% |
| England and Wales | same-day, raw | 137,915 | 31.90% | 3.91% | 27.99% |
| France | raw, 1 to 730 days | 294,539 | 39.89% | 26.37% | 13.52% |
| France | same-day, raw | 218,618 | 14.90% | 0.88% | 14.03% |

### Appendix G. Assessor-field-absence check and reproduction

A pre-registered check for an assessor, inspector or scheme identifier returned an absence in both live registers. The published England and Wales bulk register carries 93 columns and none of them identifies the assessor. The French dpe03existant open schema carries 230 fields and no assessor identifier, only the date of the diagnostician's site visit. The assessor-versus-dwelling variance decomposition is therefore not identified from open data in either register and is recorded as a data limitation rather than attempted. The certificate counts, keys, pair counts and every rate in this paper are reproduced by the pipeline in the project code directory from the two processed parquet files; the England and Wales build reproduced its results file identically on a second full run, and every raw French department file carries a recorded sha256 digest in the data manifest and the download results file.
