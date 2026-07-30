# UK-35 RESULTS - test-retest reliability of the energy label, from repeat certificates in three national registers (G1+G2)

All numbers below are computed by the pipeline in `code/` on real data: the
England and Wales domestic EPC register (23,568,263 certificates on disk, read
in place), the French ADEME DPE open register (dpe03existant, 3,857,497 rows
across the 34 pre-registered departements, downloaded per departement) and the
Netherlands EP-Online register (the v20260701 complete file, 6,185,693
certificate rows, plus the 30 retained daily mutation files). Nothing is
estimated, assumed or carried over from Stage 0 without recomputation. SEED=0,
deterministic; there is no sampling anywhere in the pipeline. The England and
Wales build was re-run end to end and its results JSON reproduced identically
(ex-runtime); the analysis scripts are pure functions of the processed panels
and reproduce identically on re-run; every raw French file carries a sha256 in
`data/raw/MANIFEST.md` and `results/fr_download.json`.

Scripts, run in order: `00_stage0.py` (the gate), `01_fr_download.py` (the
French per-departement download, idempotent and resumable), `02_ew_build.py`
(England and Wales pair build with the characteristics-identical restriction
and RdSAP-revision dating), `03_fr_build.py` (the France BAN-key build with
appartement disambiguation and same-day-pair handling), `04_headline.py` (the
named statistic, fixed before the attack), `05_attack.py` (the two
pre-specified attacks), `06_reliability.py` (kappa and the transition
matrices), `07_reliability_extra.py` (the measurement-reliability referee
follow-ups: boundary-specific noise floors, Bowker and Stuart-Maxwell symmetry
tests, and Gwet AC1/AC2, all recomputed from the released matrices),
`08_nl_totaalbestand_duplicates.py` (the evidence that the Dutch complete file
retains no superseded certificates), `09_nl_mutation_pairs.py` (the Dutch
mutation-replay pair build), `10_matched_inflow.py` (the matched
one-month-inflow recomputation that puts all three registers on one sampling
basis). Machine-readable outputs: `results/ew_build.json`,
`results/fr_build.json`, `results/fr_download.json`, `results/headline.json`,
`results/attack.json`, `results/reliability.json`,
`results/reliability_extra.json`, `results/nl_totaalbestand_keycensus.json`,
`results/nl_totaalbestand_duplicates.json`, `results/nl_mutation_pairs.json`,
`results/matched_inflow.json`.

Outside that order, `code/nl_build_pairs.py` rebuilds the Dutch panel for any date
range from the checksummed daily capture in
`_shared-infrastructure/data/snapshots/ep_online/mutations/` rather than from the
paper's own one-off pull, so the Dutch leg does not depend on a retrieval that
cannot be repeated. Run over the published window it reproduces every published
Dutch figure exactly (34 checked figures: 41,288 supersession pairs, 129,908
mutation records, the baseline high-water mark, zero sequence gaps, and all six
ladder rungs on pair count, dwelling count, rate and both Wilson bounds), and its
outputs are `results/nl_build_pairs.json` and
`data/processed/nl_repeat_pairs_2026-07-01_2026-07-29.csv`. The window, what is
permanently unrecoverable, the growth rate of the archive and the file-by-file
provenance of the published figures are set out in `REPLICATION.md`.

Scope, binding on the abstract: this is a THREE-register audit. England and
Wales at census scale and France at scale on the BAN address key are stock
samples of repeat pairs; the Netherlands is a one-month inflow sample
reconstructed by mutation replay, and is not the same sampling basis, which is
why Finding 0 below exists and why the headline cross-register comparison is
made on a matched basis rather than on the stock figures. Scotland remains a
register-curation finding and not an analysis leg: its open quarterly extract
retains one certificate per dwelling, so repeat pairs are structurally absent
from what is published (at most 9 repeated dwelling keys in 1.5 million rows
over ten years).

## Finding 0 (the sampling-basis correction, computed before any three-country claim)

The three registers do not hand over the same object, and setting their rates
side by side without saying so would have been the single largest error
available to this paper. England and Wales and France publish, or can be made
to yield, the whole accumulated stock of consecutive repeat pairs: 5,283,737
pairs over 2012 to 2026 and 555,551 over 2021 to 2026. The Netherlands publishes
no stock of superseded certificates at all (Finding 7), so its pairs exist only
as an inflow: every supersession the register recorded in the 29 days
2026-07-01 to 2026-07-29, and nothing before 2026-06-30 in any EP-Online
product.

The mirror, built in `code/10_matched_inflow.py`. A Dutch pair enters because
its SECOND certificate was registered inside the window; its first certificate
is whatever the register held for that dwelling immediately before. The England
and Wales and France equivalents are therefore the consecutive pairs whose
second certificate is lodged inside one calendar month, which have the same
structure rung for rung. Pooling every month back together reproduces the stock
exactly, so the whole difference between the two bases is which month, and that
is measured rather than assumed: the ladder is computed for every calendar month
in each register (144 months in England and Wales, 59 in France), and the
matched figure is the newest complete month, which is the position the Dutch
window occupies in its own register.

| register | basis | window | pairs | disagree | 95% CI |
|---|---|---|---:|---:|---|
| England and Wales | one-month inflow (matched) | 2026-06 | 832 | 49.88% | 46.49 to 53.27 |
| France | one-month inflow (matched) | 2026-06 | 1,192 | 31.38% | 28.81 to 34.07 |
| Netherlands | one-month inflow | 2026-07-01 to 2026-07-29 | 443 | 27.54% | 23.59 to 31.88 |
| England and Wales | stock, all months pooled | 2012 to 2026 | 207,217 | 31.47% | 31.27 to 31.67 |
| France | stock, all months pooled | 2021 to 2026 | 117,624 | 17.41% | 17.20 to 17.63 |
| Netherlands | stock | does not exist in any EP-Online product | - | - | - |

The recomputation moves the England and Wales figure a great deal: 31.47 per
cent on the stock against 49.88 per cent on the matched month, a difference of
18.41 percentage points, and France moves 13.96 points the same way (17.41 to
31.38 per cent). That is a finding about how these rates are constructed, and
the correct reading of it is not that the stock figure is biased. Across the 144
England and Wales months with at least 500 headline pairs the monthly rate has a
median of 31.49 per cent, which is the stock figure of 31.47 per cent to within
0.02 of a percentage point. What the monthly series shows instead is that a
single month is a very poor estimate of the quantity: the England and Wales
monthly rate runs from 6.34 to 65.23 per cent with an interquartile range of
25.30 to 42.48 per cent, and the newest month happens to sit high in that
distribution. France behaves the same way with a real level shift as well: its
monthly median is 22.68 per cent against a stock rate of 17.41 per cent, because
the French stock is dominated by high-volume very-short-gap early months.

The variance decomposition puts a number on it. Splitting the variance of the
monthly rate into the binomial part that a single window's Wilson interval
already carries and the between-month part that it does not:

| register | months | mean monthly rate | sd of monthly rate | sd within-month binomial | sd between-month | design effect | interval inflation |
|---|---:|---:|---:|---:|---:|---:|---:|
| England and Wales | 144 | 34.22% | 12.02 pp | 1.51 pp | 11.93 pp | 63.5 | 7.97x |
| France | 59 | 22.41% | 7.87 pp | 1.32 pp | 7.76 pp | 35.8 | 5.98x |

A one-month-inflow estimate is therefore exposed to roughly sixty-four times the
variance its own Wilson interval reports in England and Wales and thirty-six
times in France. The Dutch interval of 23.59 to 31.88 per cent is a
within-window binomial interval and is quoted as such throughout; the honest
statement of what one Dutch month establishes about the Dutch register in
general is much weaker than that interval alone suggests, and no Dutch claim in
this paper rests on the width of it. This is a limitation of the one-month
design, not of the Dutch register.

Two further compositional differences are measured rather than assumed. The
England and Wales matched month is affected by the RdSAP 10 go-live: because the
within-method restriction requires both certificates in the same era, the
within-method population collapses from 8,782 pairs in 2025-06 to 1,020 in
2025-07 and has recovered only to 4,920 by 2026-06, so the matched month is
carried disproportionately by pairs short enough to sit entirely inside the new
era. The last complete month before that go-live, 2025-06, gives 43.25 per cent
on 689 pairs (least favourable cut 38.90 per cent), so the matched-basis level is
high with or without the RdSAP 10 transition, but less so without it. And the
gap composition differs: 95.56 per cent of the Dutch headline pairs are within
ninety days with a median gap of 15 days, against 61.90 per cent and 69 days in
the England and Wales matched month and 70.33 per cent and 43 days in the
England and Wales stock. The Dutch panel is the shortest-interval of the three.

Every rate in this file is labelled with its basis. Where a number is quoted
without qualification it is the stock basis for England and Wales and France and
the one-month window for the Netherlands, and the matched-basis figures are the
ones used for cross-register comparison.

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
- Netherlands: supersession pairs on the same BAG addressable-object key, 1 to
  730 days apart by survey date (Opnamedatum), same building class, identical
  Berekeningstype (within-method), with identical building type, building
  subtype, construction year and thermal-zone floor area
  (characteristics-identical). The estimand is the same one; only the route to
  the pairs differs, and it is an inflow rather than a stock (Finding 0).
  Thresholds: the E-or-worse boundary that carries the Dutch rental-sector
  label points and the C-or-better boundary used for the England and Wales
  comparison.

The two attacks were pre-specified with the statistic: (1) unrecorded genuine
renovation masquerading as noise, which the raw short-interval rate must shed
materially under the characteristics-identical restriction or the measure is
confounded; (2) selection into re-certification, which is triggered by sale,
rental and retrofit and is therefore not a random sample of the stock.

## Finding 1 (headline) - both attacks weaken the raw number; a large, renovation-proof disagreement survives

The headline population, characteristics-identical and within-method, 1 to 730
days apart (counts beside rates as the rare-event rule requires; Wilson 95 per
cent intervals):

| register (basis) | pairs | dwellings | disagree | 95% CI | towards A | towards G | 2+ bands |
|---|---:|---:|---:|---|---:|---:|---:|
| England and Wales (stock) | 207,217 | 198,119 | 31.47% | 31.27 to 31.67 | 27.99% | 3.48% | 3.55% |
| France, pooled (stock, 34 dept) | 117,624 | 91,136 | 17.41% | 17.20 to 17.63 | 14.15% | 3.26% | 3.31% |
| France, maison-only (stock, clean key) | 31,831 | - | 23.43% | 22.97 to 23.90 | 18.58% | 4.84% | - |
| England and Wales (matched inflow, 2026-06) | 832 | 827 | 49.88% | 46.49 to 53.27 | 47.36% | 2.52% | - |
| France (matched inflow, 2026-06) | 1,192 | - | 31.38% | 28.81 to 34.07 | 27.60% | 3.78% | - |
| Netherlands (inflow, 2026-07) | 443 | 403 | 27.54% | 23.59 to 31.88 | 25.28% | 2.26% | 11.74% |

Statutory-threshold flips on the same pairs (share whose mandate status changes
between the two certificates, no recorded change to the dwelling):

| register (basis) | threshold | flip share | 95% CI |
|---|---|---:|---|
| England and Wales (stock) | proposed PRS EPC C (2030) | 14.32% | 14.17 to 14.47 |
| England and Wales (stock) | MEES E (in force) | 3.92% | 3.83 to 4.00 |
| France, pooled (stock) | G ban (2025) | 1.58% | 1.51 to 1.65 |
| France, pooled (stock) | F ban (2028) | 4.42% | 4.30 to 4.54 |
| France, pooled (stock) | E ban (2034) | 6.76% | 6.62 to 6.91 |
| England and Wales (matched inflow) | proposed PRS EPC C (2030) | 38.94% | 35.69 to 42.30 |
| England and Wales (matched inflow) | MEES E (in force) | 1.92% | 1.19 to 3.10 |
| France (matched inflow) | G ban (2025) | 2.60% | - |
| France (matched inflow) | E ban (2034) | 11.66% | - |
| Netherlands (inflow) | E or worse | 6.55% | 4.60 to 9.24 |
| Netherlands (inflow) | C or better | 7.22% | 5.16 to 10.02 |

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
cent unweighted). All of those are stock-basis numbers.

On the matched one-month-inflow basis, which is the basis on which the three
registers are comparable, the least favourable cut is taken as the lowest rate
any pre-specified robustness cut of the same estimand produces, computed as an
explicit minimum over a named candidate set in `code/10_matched_inflow.py`:

| register | headline (matched) | candidate cuts | least favourable | winning cut |
|---|---:|---|---:|---|
| England and Wales | 49.88% | register-reweighted and retrofit-stripped 44.67% | 44.67% | reweighted, retrofit removed |
| France | 31.38% | register-reweighted 28.90%; maison-only 33.52% | 28.90% | register-reweighted |
| Netherlands | 27.54% | existing-stock-only 27.43%; register-reweighted 51.34% | 27.43% | both certificates existing stock |

The matched basis therefore gives HIGHER numbers than the stock basis for the
two registers that have both, and the Netherlands is the lowest of the three
rather than sitting between England and Wales and France as a stock-against-
inflow comparison would have suggested. Because the stock basis is the more
conservative one where it exists, the single most conservative statement the
paper can make remains the stock-basis England and Wales figure of at least 24.8
per cent, and it is quoted as such alongside the matched-basis comparison rather
than being replaced by it.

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

## Finding 7 (the third register) - the Netherlands, reconstructed by mutation replay, and what its within-method restriction costs

The Dutch complete file cannot serve this design, and that is settled on
evidence rather than assumed. Section 3.1 of the RVO manual states that the
complete file holds, for every registered building, the most recent energy label
or EI certificate and nothing else, and the file bears that out: of 5,668,514
distinct BAG addressable-object keys across 6,185,693 rows, 5,609,679 carry
exactly one certificate, and ordering every same-class same-address group by
survey date yields 98 candidate consecutive pairs in the entire file, of which
96 are same-day and exactly one falls in the 1 to 730 day window the design
needs. A register retaining supersessions would show millions.

The route that does work is replay. The daily mutation feed is an event stream
over the complete file: control code 1 adds a certificate with its full payload,
control code 2 removes one and carries only an address. When a dwelling is
re-certified the new certificate arrives as an add while the certificate it
replaces is still held, in full, in the complete file, so each add on a key the
complete file already carries is an observed supersession with both labels, both
survey dates and both sets of recorded characteristics.

Baseline alignment, and a correction. The complete file's second metadata line
carries LaatstVerwerkteMutatievolgnummer 19,743,253, the last mutation sequence
number already folded into it. The retained mutation set begins with the
previous month's last file, d20260630, whose 8,906 records all sit at or below
that number and are therefore already in the baseline; replaying them re-adds
certificates the baseline already holds and manufactures self-pairs. An earlier
run of `09_nl_mutation_pairs.py` did replay them and reported 45,837 pairs with a
restriction ladder of 3,458 short-interval pairs at 67.26 per cent, 703
within-method at 38.83 per cent and 458 characteristics-identical at 27.73 per
cent. Those figures are superseded. Filtering on the register's own high-water
mark leaves the 29-day window the design always claimed, 2026-07-01 to
2026-07-29, 129,908 records with zero sequence gaps, and the corrected
figures below. The contaminated ladder is retained in
`results/nl_mutation_pairs.json` under `anchor_contamination_diagnostic` so the
size of the error is on the record; it inflated the pair count by 4,549 and
depressed the all-pairs disagreement rate from 69.84 to 63.19 per cent, because
the spurious pairs were agreements by construction, while moving the
characteristics-identical headline by only 0.19 of a percentage point.

The corrected restriction ladder, 41,288 supersession pairs:

| cut | pairs | dwellings | disagree | 95% CI | towards A | towards G |
|---|---:|---:|---:|---|---:|---:|
| all pairs with two valid bands and dates | 39,613 | 32,919 | 69.84% | 69.38 to 70.29 | 57.48% | 12.36% |
| short interval, 1 to 730 days | 3,418 | 3,109 | 67.32% | 65.73 to 68.87 | 59.48% | 7.84% |
| + same building class | 3,401 | 3,092 | 67.19% | 65.59 to 68.74 | 59.42% | 7.76% |
| + within method (identical Berekeningstype) | 676 | 590 | 38.31% | 34.72 to 42.03 | 32.84% | 5.47% |
| + characteristics identical (headline) | 443 | 403 | 27.54% | 23.59 to 31.88 | 25.28% | 2.26% |
| + both certificates existing stock | 350 | 336 | 27.43% | 23.02 to 32.33 | 25.14% | 2.29% |

The within-method restriction is stricter in the Netherlands than anywhere else
in this paper, and that is a finding rather than a nuisance. NTA 8800 is
re-released annually, so requiring an identical Berekeningstype means requiring
the same annual release, and it cuts the short-interval sample from 3,401 pairs
to 676, an 80 per cent loss that neither of the other registers suffers. The
looser variant, both certificates under any NTA 8800 release with characteristics
identical, retains 1,108 pairs and disagrees at 54.24 per cent (Wilson 51.30 to
57.16) against 27.54 per cent within a single release. Crossing an annual NTA
8800 release boundary therefore roughly doubles the probability that the letter
moves on an unchanged dwelling. That is the same phenomenon this paper reports
for RdSAP 10 in England and Wales (50.59 per cent across the era boundary against
31.47 per cent within method) and for the July 2024 French adjustment (34.84
against 17.41 per cent), but the Dutch case is the sharpest because the
Netherlands re-releases every year rather than every several years, so a Dutch
dwelling re-certified two calendar years running is routinely measured on two
different instruments.

The renovation-proof floor and the threshold flip. On the headline population
2.26 per cent of pairs move towards G, which no renovation can produce, so the
symmetric-noise floor is 2 x 2.26 = 4.51 per cent, below the England and Wales
6.96 and French 6.52 per cent. 6.55 per cent of the headline pairs flip the
E-or-worse boundary (Wilson 4.60 to 9.24) and 7.22 per cent flip the C-or-better
boundary (5.16 to 10.02).

The selection attack on the Dutch leg is available but thin. Reweighting the 443
headline pairs to the register's own dwelling band distribution retains 98.19 per
cent of register mass but only a Kish effective n of 51, and moves the rate
upwards to 51.34 per cent; the band-by-building-type reweight retains only 26.65
per cent of register mass at an effective n of 23 and is reported but not used.
Both move the rate up rather than down, so neither is the least favourable cut,
and the Dutch least favourable cut is the existing-stock-only rung at 27.43 per
cent. The Dutch pair population over-represents the worst bands relative to the
register (F 8.89 against 2.68 per cent, G 13.33 against 2.67 per cent), which is
what the selection attack predicts, and under-represents the best.

The hard limitation, stated as a limitation and not as a choice. Only 29 days of
Dutch repeat-pair history exists anywhere. Probing the mutation endpoint day by
day on 2026-07-30 returned data for exactly 2026-06-30 to 2026-07-29 and nothing
for any earlier date tested, including 2026-06-29, 2026-01-15, 2025-07-15,
2023-07-15 and 2021-01-15. There is no historical archive endpoint, no date-range
parameter and no older complete file, so pairs before 2026-06-30 do not exist in
any EP-Online product and cannot be bought, requested or reconstructed. What is
recoverable is the flow: each monthly cycle yields on the order of forty thousand
supersession pairs, so a daily collection started now accumulates a Dutch panel
at roughly half a million pairs a year. The heavier alternative, CBS remote-access
microdata holding annual label vintages that could be stacked into multi-year
pairs, needs an institutional agreement and a fee and is recorded as an option
rather than taken.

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
  Netherlands EP-Online, the v20260701 complete file (6,185,693 rows, 42 columns)
  and the 30 retained daily mutation files (sequence numbers 19,734,348 to
  19,873,161, zero gaps), retrieved 2026-07-30 against a free personal API key
  read at run time from `.secrets/ep_online_key`, which is gitignored and appears
  in no script and in no output. Licence caveat, and it is not a small one:
  data.overheid.nl records the EP-Online webservice under "Geen open licentie",
  no open licence. The files are freely downloadable to any key holder but are
  not released under CC0 or CC BY, so the Dutch rows are analysed and reported as
  aggregates and derived statistics only and are never committed or
  redistributed. The Dutch leg is therefore not open data on the same footing as
  the England and Wales and French legs, and the paper says so rather than
  letting "three national registers" imply otherwise.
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
- Sampling basis. The single largest caveat in this file, and it is Finding 0.
  England and Wales and France are stock samples of repeat pairs; the Netherlands
  is a one-month inflow and no Dutch stock exists. Cross-register comparison is
  made on a matched one-month-inflow basis and every number is labelled with the
  basis it uses. A one-month-inflow estimate carries a between-month variance
  component roughly sixty-four times the binomial variance in England and Wales
  and thirty-six times in France, so the Dutch Wilson interval, and the matched
  England and Wales and France intervals, understate the uncertainty about their
  registers in general by around eight-fold and six-fold respectively.
- Inference. Wilson 95 per cent intervals on every rate; reweighted rates carry
  Kish effective-n Wilson intervals. On the stock basis n is in the hundreds of
  thousands, so the intervals are tight and the load-bearing uncertainty is
  specification, not sampling: the restriction ladder and the reweighting are the
  real uncertainty and are all shown. On the matched basis and in the Netherlands
  n is in the hundreds and sampling uncertainty is real, on top of the
  between-month component above.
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
  functions of the processed panels. The Dutch replay is a pure function of the
  complete file and the 30 mutation files and reproduces identically, and it also
  reproduces identically from the independent daily capture archive, whose 29
  replayed files are byte-identical to the original pull (`code/nl_build_pairs.py
  --verify`; sha256 per file in `results/nl_build_pairs.json` and in the capture
  manifest). Rebuilding the range 2026-06-30 to 2026-07-29, so that the anchor day
  is included and the high-water-mark filter has 8,906 records to drop, returns the
  same six rungs to the digit, and `--replay-all` reproduces the superseded
  pre-correction ladder exactly as well.

## What the abstract can carry

On a matched one-month-inflow basis, the only basis on which all three registers
are comparable, the letter band changes with no recorded change to the dwelling
on 49.9 per cent of 832 England and Wales pairs, 31.4 per cent of 1,192 French
pairs and 27.5 per cent of 443 Dutch pairs, and the least favourable
pre-specified cut in each register leaves 44.7, 28.9 and 27.4 per cent. On the
stock basis, which exists only in England and Wales and France and which is the
more conservative of the two, the rate is 31.5 per cent on 207,217 England and
Wales pairs and 17.4 per cent on 117,624 French pairs, falling to a
register-reweighted, retrofit-stripped 24.8 per cent in England and Wales, the
single most conservative number the paper reports. The pre-specified renovation
and selection attacks weaken the measurement from a raw 51.5 per cent (France
39.9 per cent) but do not overturn it, leaving a renovation-proof symmetric-noise
floor of at least 7.0 per cent in England and Wales, 6.5 in France and 4.5 in the
Netherlands that no renovation can explain. Weighted agreement is substantial
(quadratic kappa 0.82 in England and Wales, 0.89 in France) because most
disagreements are a single band, but the statutory thresholds sit exactly between
adjacent bands, so 12.4 to 14.3 per cent of these no-recorded-change English
repeats flip the proposed EPC C mandate, 1.6 to 6.8 per cent flip a French
rental-ban line and 6.6 per cent of Dutch pairs cross the E-or-worse boundary.
Two design facts constrain every one of those numbers and are reported as
findings rather than caveats: a single one-month window carries between-month
variance roughly sixty-four times its own binomial variance, so no single window
pins its register down; and crossing an instrument-release boundary roughly
doubles the disagreement rate, most sharply in the Netherlands, where the annual
NTA 8800 re-release means 54.2 per cent of pairs that cross a release boundary
change letter against 27.5 per cent that do not.

The energy label, on which three European statutory regimes and every
green-mortgage product condition, is not a clean property of the dwelling: it
carries a measurable, directional, mandate-relevant test-retest error. The
census-scale England and Wales repeat-pair measurement has a prior (Crawley et
al. 2019, 1.6M dwellings, whose monotonicity identification and D-to-C threshold
translation this design tests rather than originates), so no "first census-scale"
claim is made; what is new is the first register-scale test-retest measurement of
the French DPE and of the Dutch EP-Online register, the first such measurement
built from the repeat certificates the national registers themselves publish in
more than two countries, the mutation-replay reconstruction that recovers repeat
pairs from a register that publishes only current labels, the matched-inflow
correction that makes the three legs comparable at all, the per-dwelling
characteristics-identical restriction that the prior study stated could not be
built, and the selection reweighting of the pair population to the register.
