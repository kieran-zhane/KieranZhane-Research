# UK-35 RESULTS - test-retest reliability of the energy label, from repeat certificates in two national registers (G1+G2)

All numbers below are computed by the pipeline in `code/` on real data: the
England and Wales domestic EPC register (23,568,263 certificates on disk, read
in place) and the French ADEME DPE open register (dpe03existant, 3,857,497 rows
across the 34 pre-registered departements, downloaded per departement).
Nothing is estimated, assumed or carried over from Stage 0 without
recomputation. SEED=0, deterministic; there is no sampling anywhere in the
pipeline. The England and Wales build was re-run end to end and its results
JSON reproduced identically (ex-runtime); the analysis scripts are pure
functions of the two processed parquets and reproduce identically on re-run;
every raw French file carries a sha256 in `data/raw/MANIFEST.md` and
`results/fr_download.json`.

Scripts, run in order: `00_stage0.py` (the gate), `01_fr_download.py` (the
French per-departement download, idempotent and resumable), `02_ew_build.py`
(England and Wales pair build with the characteristics-identical restriction
and RdSAP-revision dating), `03_fr_build.py` (the France BAN-key build with
appartement disambiguation and same-day-pair handling), `04_headline.py` (the
named statistic, fixed before the attack), `05_attack.py` (the two
pre-specified attacks), `06_reliability.py` (kappa and the transition
matrices), `07_reliability_extra.py` (the measurement-reliability referee
follow-ups: boundary-specific noise floors, Bowker and Stuart-Maxwell symmetry
tests, and Gwet AC1/AC2, all recomputed from the released matrices).
Machine-readable outputs: `results/ew_build.json`, `results/fr_build.json`,
`results/fr_download.json`, `results/headline.json`, `results/attack.json`,
`results/reliability.json`, `results/reliability_extra.json`.

Scope carried from Stage 0 and binding on the abstract: this is a TWO-register
audit (England and Wales at census scale, France at scale on the BAN address
key). Scotland's open quarterly extract retains one certificate per dwelling,
so repeat pairs are structurally absent from what is published (at most 9
repeated dwelling keys in 1.5 million rows over ten years); the Netherlands
EP-Online register has no anonymous data route. Both are documented as
register-curation or access findings, not as analysis legs.

---

## The statistic named before the attack

Fixed in `code/04_headline.py` before either attack was run: the short-interval
(1 to 730 day) same-dwelling band-disagreement rate on within-method,
characteristics-identical repeat pairs, per register, and its translation into
statutory-threshold misclassification (the share of pairs whose mandate status
flips between the two certificates).

- England and Wales: consecutive same-UPRN certificate pairs 1 to 730 days
  apart, same RdSAP era and same report type (within-method), with identical
  recorded built form, property type, floor area (to 0.1 square metre) and
  identical informative main-heating, walls, roof and windows descriptions
  (characteristics-identical). Thresholds: the proposed private-rented-sector
  EPC C floor (C or better against D or worse) and the in-force MEES E floor.
- France: consecutive same-BAN-key pairs 1 to 730 days apart, both on the same
  side of the July 2024 small-dwelling adjustment (within-method), no
  appartement key conflict, with identical habitable surface (to 0.1 square
  metre), construction period and main-heating energy carrier, and a
  main-heating generator type that does not contradict. Thresholds: the loi
  Climat et Resilience rental bans (G from 2025, F from 2028, E from 2034).

The two attacks were pre-specified with the statistic: (1) unrecorded genuine
renovation masquerading as noise, which the raw short-interval rate must shed
materially under the characteristics-identical restriction or the measure is
confounded; (2) selection into re-certification, which is triggered by sale,
rental and retrofit and is therefore not a random sample of the stock.

## Finding 1 (headline) - both attacks weaken the raw number; a large, renovation-proof disagreement survives

The headline population, characteristics-identical and within-method, 1 to 730
days apart (counts beside rates as the rare-event rule requires; Wilson 95 per
cent intervals):

| register | pairs | dwellings | disagree | 95% CI | towards A | towards G | 2+ bands |
|---|---:|---:|---:|---|---:|---:|---:|
| England and Wales | 207,217 | 198,119 | 31.47% | 31.27 to 31.67 | 27.99% | 3.48% | 3.55% |
| France, pooled (34 dept) | 117,624 | 91,136 | 17.41% | 17.20 to 17.63 | 14.15% | 3.26% | 3.31% |
| France, maison-only (clean key) | 31,831 | - | 23.43% | 22.97 to 23.90 | 18.58% | 4.84% | - |

Statutory-threshold flips on the same pairs (share whose mandate status changes
between the two certificates, no recorded change to the dwelling):

| register | threshold | flip share | 95% CI |
|---|---|---:|---|
| England and Wales | proposed PRS EPC C (2030) | 14.32% | 14.17 to 14.47 |
| England and Wales | MEES E (in force) | 3.92% | 3.83 to 4.00 |
| France, pooled | G ban (2025) | 1.58% | 1.51 to 1.65 |
| France, pooled | F ban (2028) | 4.42% | 4.30 to 4.54 |
| France, pooled | E ban (2034) | 6.76% | 6.62 to 6.91 |

Attack outcome: WEAKENED. The pre-specified renovation attack has real teeth in
both registers. The raw short-interval disagreement rate of 51.47 per cent
(England and Wales, n 1,763,705) falls to 31.47 per cent once recorded
characteristics are held identical, a relative fall of 38.9 per cent, and the
selection attack pulls it lower still (register-reweighted 25.9 per cent,
reweighted and excluding retrofit-programme recertifications 24.8 per cent).
France falls further under the same restriction, from a raw 39.89 per cent
(n 294,539) to 17.41 per cent pooled, a relative fall of 56.4 per cent. What
survives is large and renovation-proof: even under the characteristics-identical
restriction the disagreement is strongly asymmetric towards improvement (27.99
per cent towards A against 3.48 per cent towards G in England and Wales; 14.15
against 3.26 in France), and renovation cannot make a dwelling worse, so the
downward share bounds the symmetric assessor-and-input-noise component from
below at 2 x 3.48 = 6.96 per cent (France 6.52 per cent). The finding is not
overturned: a fifth to a third of characteristics-identical short-interval
repeats change letter, a renovation-proof floor of at least 6.5 to 7.0 per cent
do so for reasons that are not renovation, and one in seven English pairs flip
the mandate boundary their landlords are legally bound by.

Under the standing least-favourable-cut rule the abstract carries, for England
and Wales, a disagreement rate of at least 24.8 per cent (register-reweighted,
retrofit-programme recertifications removed), a renovation-proof symmetric-noise
floor of at least 7.0 per cent, and a proposed-EPC-C mandate flip of at least
12.4 per cent (reweighted; 14.3 per cent unweighted); for France, a pooled
disagreement rate of 17.4 per cent (register-reweighted 17.8 per cent), a clean
maison-key rate of 23.4 per cent, a symmetric-noise floor of at least 6.5 per
cent, and a G-ban mandate flip of at least 1.4 per cent (reweighted; 1.6 per
cent unweighted).

## Finding 2 (attack 1, renovation) - the restriction ladder, direction and interval gradient

The restriction ladder, short-interval pairs (rate, n):

| cut | E&W n | E&W disagree | France n | France disagree |
|---|---:|---:|---:|---:|
| raw, 1 to 730 days | 1,763,705 | 51.47% | 294,539 | 39.89% |
| + within-method | 1,441,662 | 50.59% | 252,246 | 37.47% |
| + coarse geometry (built form, type, floor area / surface) | 526,281 | 49.34% | 131,645 | 20.78% |
| + full fabric / characteristics (headline) | 207,217 | 31.47% | 117,624 | 17.41% |

In England and Wales matching on the coarse geometry barely moves the rate; it
is matching on the recorded fabric and heating descriptions that removes the
renovation signal, and it removes it asymmetrically (the towards-A share falls
from 44.1 to 28.0 per cent while towards-G barely changes, 5.2 to 3.5 per cent).
In France the surface match does most of the work, which is consistent with
French renovations that change the recorded habitable surface. The restriction
therefore strips upward renovation moves rather than symmetric noise, as
designed.

Three further renovation probes on the England and Wales headline population:
- transaction type: 31.9 per cent of headline second certificates are lodged
  under a retrofit-programme transaction type (Green Deal, ECO, RHI, FiT, grant
  or stock-condition); removing them leaves 141,204 pairs at 27.80 per cent
  (rental-only second certs 23.22 per cent, marketed-sale-only 31.89 per cent).
- SAP score drift: across headline pairs the efficiency score moves by a mean
  of +3.4 points (median +1, tenth to ninetieth percentile -1 to +13), a small
  directional drift consistent with residual unrecorded improvement.
- interval gradient: 1 to 90 days 30.63 per cent (n 145,731), 91 to 365 days
  33.53 per cent, 366 to 730 days 33.13 per cent. The English gradient is nearly
  flat, so the disagreement is not accumulating with elapsed time the way
  genuine renovation would; most of it is present within ninety days. France
  shows a steep gradient instead (13.99 per cent at 1 to 90 days, n 96,887,
  rising to 32.37 per cent at 91 to 365 days and 37.42 per cent at 366 to 730
  days), so the French pooled rate is effectively a very-short-window estimate:
  82 per cent of French headline pairs are within ninety days, where renovation
  is least plausible, which is why the pooled French number is low.

## Finding 3 (attack 2, selection) - recertified dwellings are lower-banded, and reweighting moves the rate

The England and Wales headline pair population over-represents the
middle-to-poor bands relative to the register, exactly the segments that
disagree most. First-certificate band share, headline pairs against register:

| band | E&W pairs | E&W register | France pairs | France register |
|---|---:|---:|---:|---:|
| C | 20.1% | 33.4% | 43.6% | 38.1% |
| D | 41.1% | 37.0% | 24.0% | 29.6% |
| E | 21.7% | 12.5% | 13.0% | 14.0% |
| F | 6.4% | 2.9% | 7.2% | 5.7% |

Reweighting the England and Wales headline pairs to the register band
distribution lowers the disagreement rate to 26.24 per cent (Kish effective n
176,878, Wilson 26.04 to 26.45); reweighting to band by property type gives
25.95 per cent. The combined least-favourable defensible cut, register-reweighted
and with retrofit-programme recertifications removed, gives disagreement 24.82
per cent (24.59 to 25.05), a proposed-EPC-C flip of 12.44 per cent (12.27 to
12.62) and a MEES-E flip of 2.09 per cent. France reweighted to band by building
type barely moves (17.81 per cent, 17.58 to 18.04), because the French pair
population already tracks the register closely; its reweighted rental-ban flips
are G 1.38 per cent, F 3.62 per cent, E 6.96 per cent. Selection biases the
English raw pair rate upward, as the attack anticipated, and the abstract carries
the reweighted number.

## Finding 4 (reliability and the released artefact) - substantial weighted agreement, yet the mandate boundary is where the noise lives

Agreement beyond chance on the headline pairs: England and Wales Cohen's kappa
0.574, linearly weighted 0.706, quadratically weighted 0.822; France pooled
0.757, 0.830, 0.891 (maison-only 0.706, quadratic 0.895). Weighted agreement is
substantial because the disagreement is overwhelmingly one band: of 207,217
England and Wales headline pairs 68.5 per cent agree, 27.9 per cent differ by
exactly one band and only 3.6 per cent by two or more (France diagonal 82.6 per
cent). The band-transition matrix (the released artefact) shows the movement is
directional across the very boundary the mandate uses: in England and Wales
21,971 pairs move D to C against only 2,281 moving C to D. A one-band wobble
that any weighted agreement statistic forgives is precisely the wobble that
flips a dwelling across the proposed PRS EPC C line. The full 7 by 7 count
matrices for both registers are in `results/reliability.json`.

## Finding 4a (measurement-reliability referee follow-ups) - the boundary-specific noise floor, marginal-symmetry tests and prevalence-adjusted agreement

All numbers here are recomputed deterministically from the released 7 by 7
count matrices in `results/reliability.json` (rows = first certificate band,
columns = second; band order A..G, lower index = better) by
`code/07_reliability_extra.py`, and written to `results/reliability_extra.json`.
No number is invented and a re-run reproduces the JSON identically (ex-runtime).

Boundary-specific noise floor. The overall renovation-proof floor phi = 2 s_G is
a whole-scale quantity; its mandate-relevant twin is the same construction
applied at each statutory line, because renovation cannot cause a downward
(worsening) crossing, so twice the downward-crossing share bounds the
symmetric-noise component of the flip from below at that boundary. On the
headline (characteristics-identical, within-method, 1 to 730 day) populations:

| register / threshold | raw flip share | upward % of crossings | noise-attributable floor 2 x down | floor 95% CI |
|---|---:|---:|---:|---|
| E&W, proposed PRS EPC C (2030) | 14.32% | 91.9% | 2.32% (down 2,406 / 207,217) | 2.23 to 2.42 |
| E&W, MEES E (in force) | 3.92% | 88.4% | 0.91% (down 941) | 0.85 to 0.97 |
| France, G ban (2025) | 1.57% | 86.2% | 0.43% (down 255) | 0.38 to 0.49 |
| France, F ban (2028) | 4.42% | 89.2% | 0.95% (down 559) | 0.87 to 1.03 |
| France, E ban (2034) | 6.76% | 86.6% | 1.82% (down 1,070) | 1.71 to 1.93 |

The distinction the referees asked to be explicit: the raw flip share (for
example 14.3 per cent at the England and Wales band-C line, 12.4 per cent once
register-reweighted) is the share of no-recorded-change repeats whose legal
mandate STATUS differs between the two certificates regardless of cause, while
about 2.3 per cent is the renovation-proof, noise-attributable floor at that
same boundary. The gap between them is the (mostly upward, renovation-like)
directional component: roughly 86 to 92 per cent of all boundary crossings are
improvements. On the raw 1-to-730-day E&W population before the
characteristics-identical restriction the band-C raw flip is 23.97 per cent with
a 10.38 per cent boundary noise floor, so the restriction removes crossings
asymmetrically here too.

Marginal-symmetry tests (implemented by hand with numpy; the D-dominated drift
the paper states by eyeball, for example 21,971 D->C against 2,281 C->D in
England and Wales, is formalised). Both the Bowker test of symmetry and the
Stuart-Maxwell test of marginal homogeneity reject overwhelmingly on both
headline matrices:

| register | Bowker chi-square (df) | Stuart-Maxwell chi-square (df) | p |
|---|---:|---:|---|
| England and Wales | 39,938.0 (20) | 38,048.9 (6) | < 1e-300 |
| France, pooled | 8,469.2 (20) | 7,773.9 (6) | < 1e-300 |

(Bowker df is 20 not 21 because the A<->G off-diagonal pair is empty in both
headline matrices and contributes nothing.) The transition process is not
symmetric and the marginals are not homogeneous: the second certificate is
systematically better-banded than the first, at overwhelming significance.

Gwet's AC1 and AC2 (quadratic-weighted) beside Cohen and weighted kappa, the
kappa-paradox check on the D-heavy marginals:

| register | Cohen kappa | quad kappa | Gwet AC1 | Gwet AC2 (quad) |
|---|---:|---:|---:|---:|
| England and Wales | 0.574 | 0.822 | 0.641 | 0.963 |
| France, pooled | 0.757 | 0.891 | 0.802 | 0.975 |

The moderate unweighted Cohen kappa is partly a prevalence artefact: Gwet's AC1,
which is stable under the skewed D-dominated marginals, is materially higher
(0.641 against 0.574 in England and Wales), and the quadratic-weighted AC2
(0.963) exceeds the quadratic kappa (0.822) for the same reason. The
substantive reading is unchanged and if anything strengthened: chance-corrected
agreement is high on the ordered scale precisely because almost all
disagreement is a single band, which is exactly the wobble that crosses a
statutory line.

Caveat on phi as a lower bound. phi = 2 s_G bounds symmetric noise from below
only if the short-interval disagreement is not itself net-worsening. The
same-day pairs (a genuinely zero-elapsed-time control, excluded from the
headline) are net-worsening in both registers: in France 14.03 per cent
move towards G against only 0.88 per cent towards A (n 218,618), and in
England and Wales 27.99 per cent towards G against 3.91 per cent towards A
(n 137,915), a directional correction process rather than symmetric noise.
If any of that same-day net-worsening leaks into the
1-to-730-day pairs, s_G is inflated by that leakage and phi = 2 s_G then
overstates, not understates, the symmetric-noise component. The floor is
therefore conservative as a symmetric-noise bound only under the assumption
that the short-interval downward moves are symmetric assessor noise and not a
directional correction; where they are directional, phi should be read
as a bound on total non-improving instability rather than on symmetric noise
specifically.

## Finding 5 (RQ2, France leg) - maison and appartement, same-day pairs, and the 2024 method break

France yields 555,551 consecutive same-key pairs, 281,435 maison and 274,116
appartement. The maison key (one BAN address is one house) is clean and gives
the defensible French rate: 31,831 characteristics-identical short-interval
maison pairs disagree at 23.43 per cent (95 per cent 22.97 to 23.90), higher
than the pooled 17.41 per cent because the appartement key (BAN plus normalised
dwelling-level address supplement) is coarser and pairs 85,793 flats at 15.18
per cent. 10,181 appartement pairs whose recorded floor numbers conflict are
excluded as key conflicts; the residual appartement rate remains a lower bound
depressed by any same-address over-merging, so the maison-only rate is the clean
French leg and the pooled rate is a floor. Same-day pairs (218,618, disagreement
14.90 per cent) are counted and characterised but never enter the headline band,
which requires a gap of at least one day. The July 2024 small-dwelling
adjustment is dated and held out of the headline: pairs straddling it disagree
at 34.84 per cent (n 10,274, 30.2 per cent towards A), the instrument-change
measurement reported separately.

## Finding 6 (RQ2, instrument changes) - the method vintage is a larger disruptor than the assessor, and is dated not pooled

Method-vintage transitions are held out of the headline and measured
separately, never pooled. In England and Wales a characteristics-identical
short-interval pair whose second certificate falls under the new RdSAP 10
methodology (in force from mid-2025) disagrees at 50.59 per cent (n 1,441, 43.4
per cent towards A, 7.2 per cent towards G), against 31.44 per cent for all
other cross-era characteristics-identical pairs (n 14,812) and 31.47 per cent
within method. The 2025 method switch alone therefore moves the label more than
assessor noise does, which is exactly why the within-method restriction is
load-bearing. France is the same: pairs straddling the July 2024 small-dwelling
adjustment disagree at 34.84 per cent against 17.41 per cent within method
(n 10,274). Instrument changes are treated as dated objects of study in both
registers, never silently pooled.

Assessor-identifier field check (an RQ2 pre-registration): the published
England and Wales bulk register carries no assessor, inspector or scheme
identifier among its 93 columns, and the French dpe03existant open schema
carries none either (only date_visite_diagnostiqueur, the assessor's visit
date). The assessor-versus-dwelling variance decomposition the design hoped for
is therefore not identified from open data in either register, and is recorded
as a documented data limitation rather than attempted.

---

## Provenance, caveats and known limits

- Data. England and Wales domestic EPC register (`02-datasets/data/raw/epc`,
  certificates-2012 to certificates-2026, 23,568,263 rows), read in place, not
  duplicated. France ADEME dpe03existant, Licence Ouverte / Etalab 2.0, no
  registration: the 34 pre-registered departements with BAN departement code up
  to and including "33", downloaded exhaustively per departement (3,857,497 rows,
  about 136 MB), sha256 per file in `data/raw/MANIFEST.md` and
  `results/fr_download.json`; well inside the 2 GB candidate cap. Original French
  field names and their English translation mapping are in the manifest.
- Estimand and selection. Repeat certification is triggered by sale, rental and
  retrofit; the pair population is selected and is characterised, not assumed
  representative. No claim is made about never-recertified stock. The
  register-reweighted rate is the abstract's number.
- What the characteristics-identical restriction can and cannot do. It holds
  identical the recorded fields the register publishes (built form, property
  type, floor area and the fabric and heating descriptions in England and Wales;
  surface, construction period and heating in France; France has no published
  walls, roof or windows description, so its restriction is weaker than the
  English one and its levels are not exactly comparable). It cannot hold
  identical the many further RdSAP or DPE inputs that are not published at the
  certificate level, so the residual disagreement reflects those unpublished
  inputs plus genuine unrecorded change plus assessor discretion, and it is
  reported as a bounded quantity, never a point measurement of a single
  mechanism. (The French main-heating generator-type field
  `type_generateur_chauffage_principal` is null or empty for 77.6 per cent of
  the 3,857,497 open-data rows - recomputed in
  `results/reliability_extra.json`, not the 79 per cent stated in the
  manuscript - which is why the headline restriction uses it as a
  non-contradiction filter rather than an equality filter.) The downward share
  and the symmetric-noise floor are the
  renovation-proof lower bounds; the full restricted rate is the upper bound on
  assessor-and-input instability. The within-register attack logic (a large raw
  rate falling under the restriction, with a directional residual) is the robust
  cross-register parallel, not the exact level.
- France key quality. Pairing rests on the BAN address key because the open
  register purges replaced certificates (the explicit replacement key
  numero_dpe_remplace resolves for none of them, Stage-0 check 1). A maison BAN
  is one dwelling and pairs cleanly; an appartement is disambiguated by its
  normalised dwelling-level address supplement and pairs with a recorded but
  conflicting floor number are excluded as key conflicts. The maison-only rate
  is the clean French leg and the pooled rate is reported as a lower bound.
- RdSAP revision dating. Eras are assigned by lodgement date at the approximate
  in-force dates of RdSAP 2009, RdSAP 2012 v9.92 (2014), v9.93/9.94 (2017) and
  RdSAP 10 (2025). The within-method restriction moves the raw rate by less than
  one point (51.47 to 50.59 per cent), so the headline does not depend on the
  exact boundaries; pinning them against the BRE convention documents is a named
  G3 obligation.
- Inference. Wilson 95 per cent intervals on every rate; reweighted rates carry
  Kish effective-n Wilson intervals. n is in the hundreds of thousands, so the
  intervals are tight and the load-bearing uncertainty is specification, not
  sampling: the restriction ladder and the reweighting are the real uncertainty
  and are all shown.
- Framing. This is an internal-consistency audit of the instrument (label
  against label, same dwelling); no metered consumption anywhere (the UK-12
  boundary); no causal claim; transition matrices, kappa, directional
  decomposition and threshold-adjacency shares only.
- Not covered here. The register-wide Monte Carlo reclassification exposure at
  each statutory boundary (how many million dwellings in the whole stock sit
  within one measured noise band of a threshold) is the G4 deliverable and is
  not asserted here; this gate measures the per-pair flip share, not the stock
  count. The mandatory novelty re-scan (Hardy and Glew successors 2020 to 2026;
  any cross-register reliability audit) is the G3 obligation.
- Determinism. SEED=0 throughout; the England and Wales build reproduced its
  results JSON identically on a second full run; the analysis scripts are pure
  functions of the two processed parquets.

## What the abstract can carry

Across 207,217 characteristics-identical, within-method, short-interval
same-dwelling repeat certificate pairs in England and Wales (and 117,624 in
France), the letter band changes with no recorded change to the dwelling in 31.5
per cent of cases (France 17.4 per cent pooled, 23.4 per cent on the clean
single-house key); the pre-specified renovation and selection attacks weaken this
from a raw 51.5 per cent (France 39.9 per cent) but do not overturn it, leaving a
register-reweighted, retrofit-stripped least-favourable rate of 24.8 per cent
(England and Wales) and a renovation-proof symmetric-noise floor of at least 7.0
per cent (France 6.5 per cent) that no renovation can explain. Weighted
agreement is substantial (quadratic kappa 0.82 in England and Wales, 0.89 in
France) because most disagreements are a single band, but the statutory
thresholds sit exactly between adjacent bands, so 12.4 to 14.3 per cent of these
no-recorded-change repeats flip the proposed English EPC C mandate and 1.6 to
6.8 per cent flip a French rental-ban line. The energy label, on which three
European statutory regimes and every green-mortgage product condition, is not a
clean property of the dwelling: it carries a measurable, directional,
mandate-relevant test-retest error. The census-scale England and Wales
repeat-pair measurement has a prior (Crawley et al. 2019, 1.6M dwellings, whose
monotonicity identification and D-to-C threshold translation this design tests
rather than originates), so no "first census-scale" claim is made; what is new
is the first register-scale test-retest measurement of the French DPE, the first
such measurement built from the repeat certificates the national registers
themselves publish in more than one country, the per-dwelling
characteristics-identical restriction that the prior study stated could not be
built, and the selection reweighting of the pair population to the register.
