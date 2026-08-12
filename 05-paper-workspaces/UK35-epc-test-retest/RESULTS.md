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

After the red team returned CLAIM_FAILS, `code/9x_redteam_fixes.py` recomputes
every contested quantity and writes `results/redteam_fixes.json`. It supersedes
`results/matched_inflow.json` wherever the two disagree, and the section
"Red-team corrections" below is the authority for all three registers on the
matched basis, for the Dutch selection attack, for the least-favourable-cut rule
and for the directional reading of attack one. Where a claim could not be
rescued it is withdrawn there by name rather than softened.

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
retains one certificate per dwelling, so repeat pairs are structurally absent  [WITHDRAWN 2026-08-12 after the protocol-v2 run; not licensed, do not reinstate]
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
in each register (171 months in England and Wales and 61 in France, of which 144
and 59 carry enough pairs to enter the variance decomposition at the minimum-pair
filters of 500 and 200 respectively, both filters now stated), and the matched
figure is the newest complete month, which is the position the Dutch window
occupies in its own register.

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
31.38 per cent). An earlier draft of this section read that difference as
evidence that the stock figure is unbiased and that only the single-window design
is noisy. That reading was refuted by the paper's own monthly series and is
WITHDRAWN; see the correction at C1 below. The England and Wales monthly series
carries a secular trend of +0.1537 percentage points per month (r 0.533,
p 6.0e-12), a fitted rise of 21.98 points across 144 months, so 13.73 of the
18.41-point basis effect is trend and only 4.68 points is which month. The stock
rate is the pair-weighted mean of the monthly rates by construction, so a
fourteen-year average over a series that has roughly doubled is a biased estimate
of the current register, and the correct statement is the opposite of the one this
section used to make. France shows no significant trend (slope +0.063 points per
month, p 0.30) but a real level shift: its monthly median is 22.68 per cent
against a stock rate of 17.41 per cent, because the French stock is dominated by
high-volume very-short-gap early months.

The variance decomposition puts a number on it. Splitting the variance of the
monthly rate into the binomial part that a single window's Wilson interval
already carries and the between-month part that it does not:

| register | months | mean monthly rate | sd of monthly rate | sd within-month binomial | sd between-month | design effect | interval inflation |
|---|---:|---:|---:|---:|---:|---:|---:|
| England and Wales | 144 | 34.22% | 12.02 pp | 1.51 pp | 11.93 pp | 63.5 | 7.97x |
| France | 59 | 22.41% | 7.87 pp | 1.32 pp | 7.76 pp | 35.8 | 5.98x |

A one-month-inflow estimate is therefore exposed to 63.5 times the variance its
own Wilson interval reports in England and Wales and 35.8 times in France. Three qualifications, all added after the red team. The 63.5 is
the design effect, total over within; the ratio of the between-month component
alone to the binomial component is 62.5. Roughly three tenths of the England and
Wales between-month component is the secular trend of C1 rather than exchangeable
noise: detrending the series takes the design effect to 45.6 and the inflation
factor to 6.75x. And the number is sensitive to the undisclosed minimum-pairs
filter, running 46.9 at no filter, 49.6 at 200 pairs, 63.5 at the 500 used here
and 100.3 at 1,000, so it is quoted with its filter. The Dutch interval of 23.59
to 31.88 per cent is a within-window binomial interval that also ignores hard
within-window clustering on postcode; the cluster bootstrap interval of 17.21 to
44.02 per cent at C6 is the one the paper carries.

Two further compositional differences are measured rather than assumed. The
England and Wales matched month is affected by the RdSAP 10 go-live: because the
within-method restriction requires both certificates in the same era, the
within-method population collapses from 8,782 pairs in 2025-06 to 1,020 in
2025-07 and has recovered only to 4,920 by 2026-06, so the matched month is
carried disproportionately by pairs short enough to sit entirely inside the new
era. The last complete month before that go-live, 2025-06, gives 43.25 per cent
on 689 pairs, and its least favourable specification cut is 34.23 per cent, so the
matched-basis level is high with or without the RdSAP 10 transition, but less so
without it; that window sensitivity is reported at C3 rather than folded into the
cross-register table, because comparability requires one window per register. And
the gap composition differs: 93.68 per cent of the Dutch headline pairs are within
ninety days with a median gap of 7 days (corrected from 95.56 per cent and 15 days
at C2), against 61.90 per cent and 69 days in the England and Wales matched month
and 70.33 per cent and 43 days in the England and Wales stock. The Dutch panel is
the shortest-interval of the three.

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
repeats change letter, a renovation-proof floor of at least 6.0 to 6.9 per cent
do so for reasons that are not renovation, and one in seven English pairs flip
the mandate boundary their landlords are legally bound by.

Under the least-favourable-cut rule as restated at C3 the abstract carries, for
England and Wales, a disagreement rate of at least 25.6 per cent (one-year  [WITHDRAWN 2026-08-12 after the protocol-v2 run; not licensed, do not reinstate]
interval, strict fabric, reweighted by band and property type) with a lowest
subpopulation cut of 22.9 per cent on rental second certificates, a
renovation-proof symmetric-noise floor of at least 6.9 per cent, and a
proposed-EPC-C mandate flip of at least 13.0 per cent (14.3 per cent on the
headline cut unweighted); for France, a disagreement rate of at least 15.1 per
cent (one-year interval, identical calculation release) with a lowest
subpopulation cut of 13.4 per cent on the appartement key, a clean maison-key
rate of 23.4 per cent, a symmetric-noise floor of at least 6.0 per cent, and a
G-ban mandate flip of at least 1.3 per cent. All of those are stock-basis
numbers. The earlier version of this paragraph quoted 24.8 per cent for England
and Wales, which is a subpopulation cut rather than a specification cut, and
quoted the French headline unchanged because the identical-release cut had never
been brought into the candidate set.

On the matched one-month-inflow basis, which is the basis on which the three
registers are comparable, the least favourable cut is taken as the lowest rate
any pre-specified robustness cut of the same estimand produces, computed as an
explicit minimum over a named candidate set in `code/10_matched_inflow.py`:

| register | headline (matched) | candidate cuts | least favourable | winning cut |
|---|---:|---|---:|---|
| England and Wales | 49.88% | register-reweighted and retrofit-stripped 44.67% | 44.67% | reweighted, retrofit removed |
| France | 31.38% | register-reweighted 28.90%; maison-only 33.52% | 28.90% | register-reweighted |
| Netherlands | 27.54% | existing-stock-only 27.43%; register-reweighted 51.34% | 27.43% | both certificates existing stock |

That table is SUPERSEDED by C3 below. The candidate sets above were hand-picked,
structurally different across the three registers, and excluded lower values the
same pipeline computes. Under the mechanical full-factorial rule at C3 the
matched-basis least favourable specification cuts are 44.12, 28.24 and 24.15 per
cent, with subpopulation minima of 31.51, 20.61 and 23.43, and the stock-basis
specification cuts are 25.60 and 15.06 per cent with subpopulation minima of 22.86
and 13.39.

The matched basis therefore gives HIGHER numbers than the stock basis for the two
registers that have both. It does not order the three registers: on the published
twelve-band scale the Netherlands and France differ at z -1.50, p 0.134, and on
the commensurable seven-band scale the nominal separation does not survive either
the Dutch within-window clustering or the between-month component (C6). The claim
that the Netherlands is the lowest of the three is WITHDRAWN. Because the stock
basis is the more conservative one where it exists, the most conservative
statement the paper can make is the stock-basis England and Wales specification
cut of 25.6 per cent, with a subpopulation minimum of 22.9 per cent on rental
second certificates, and both are quoted rather than one of them.

## Finding 2 (attack 1, renovation) - the restriction ladder, direction and interval gradient

The restriction ladder, short-interval pairs (rate, n):

| cut | E&W n | E&W disagree | France n | France disagree |
|---|---:|---:|---:|---:|
| raw, 1 to 730 days | 1,763,705 | 51.47% | 294,539 | 39.89% |
| + within-method | 1,441,662 | 50.59% | 252,246 | 37.47% |
| + coarse geometry (built form, type, floor area / surface) | 526,281 | 49.34% | 131,645 | 20.78% |
| + full fabric / characteristics (headline) | 207,217 | 31.47% | 117,624 | 17.41% |

In England and Wales matching on the coarse geometry barely moves the rate; it is
matching on the recorded fabric and heating descriptions that takes it down. An
earlier draft added that the restriction removes disagreement asymmetrically, the
towards-A share falling from 44.1 to 28.0 per cent while towards-G barely changes
from 5.2 to 3.5, and read that as corroborating the prior study's monotonicity
identification. That comparison is between percentage-point movements on very
different bases, and it does not survive a ratio test: in counts the fabric rung
retains 24.99 per cent of the upward mass and 26.15 per cent of the downward mass,
and the A to G odds move only 8.42 to 8.05. The claim is WITHDRAWN; see C7. What
replaces it is a zero-elapsed-time placebo that can fail and does fail in France,
also at C7.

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

Caveat on phi as a lower bound, WITHDRAWN. An earlier draft argued that phi = 2
s_G may overstate rather than understate symmetric noise, on the ground that the
same-day pairs are net-worsening in both registers (France 14.03 per cent towards
G against 0.88 towards A; England and Wales 27.99 against 3.91). That direction is
an artefact of the pair builders' sort keys, which use band ascending as the
tiebreak when the lodgement day and the survey day both tie, so the better band is
always placed first. Among the 121,331 England and Wales same-day pairs with an
identical inspection date the share towards A is exactly 0.000000, and among the
208,537 French same-day pairs with an identical visit date it is exactly 0.000000,
which is impossible in data. Same-day pairs whose survey dates genuinely differ
run the other way. The caveat and the direction it rests on are withdrawn; see C8.
The headline is unaffected, because it requires a lodgement gap of at least one
day, so band never breaks a tie inside it. phi is therefore reported as what it
is, twice the observed towards-G share under an assumption of symmetric noise,  [WITHDRAWN 2026-08-12 after the protocol-v2 run; not licensed, do not reinstate]
with no directional correction argued either way.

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
which requires a gap of at least one day. That gap is the ESTABLISHMENT gap, not
the diagnostician visit gap: 97,810 of the 117,624 French headline pairs (83.16
per cent) share a visit date and 1,441 have a negative visit gap, so the exclusion
of single-survey pairs is not performed on the survey clock and the earlier
wording overstated it. On the 18,373 genuine repeat-survey French pairs the rate
is 31.30 per cent with a towards-G share of 6.70, so the survey clock raises the
French figure rather than lowering it (C8). The July 2024 small-dwelling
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
within method. The 2025 method switch alone therefore moves the label more than  [WITHDRAWN 2026-08-12 after the protocol-v2 run; not licensed, do not reinstate]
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
is therefore not identified from open data in either register, and is recorded  [WITHDRAWN 2026-08-12 after the protocol-v2 run; not licensed, do not reinstate]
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
57.16). That 54.24 is the POOLED any-release rate and was misdescribed as the
cross-release rate; corrected at C8, the 1,108 pairs split into 738 cross-release
at 68.29 per cent (Wilson 64.85 to 71.55) and 370 within a single release at 26.22
per cent (21.99 to 30.93). Crossing an annual NTA 8800 release boundary therefore
multiplies the probability that the letter moves on an unchanged dwelling by 2.6,
not by 2. That is the same phenomenon this paper reports
for RdSAP 10 in England and Wales (50.59 per cent across the era boundary against
31.47 per cent within method) and for the July 2024 French adjustment (34.84
against 17.41 per cent), but the Dutch case is the sharpest because the
Netherlands re-releases every year rather than every several years, so a Dutch
dwelling re-certified two calendar years running is routinely measured on two
different instruments.

The renovation-proof floor and the threshold flip. On the headline population 2.26
per cent of pairs move towards G on the twelve-band Dutch scale and 1.58 per cent
on the seven-band scale the Methods specify, so the symmetric-noise floor is 4.51
per cent natively and 3.16 per cent on the comparable scale, below the England and
Wales 6.86 and French 6.05 per cent. 6.55 per cent of the headline pairs flip the
E-or-worse boundary (Wilson 4.60 to 9.24) and 7.22 per cent flip the C-or-better
boundary (5.16 to 10.02); neither boundary falls inside the A family, so both are
unchanged by the scale (C5).

The selection attack on the Dutch leg. An earlier draft called it available but
thin and set it aside, reporting a band-only reweight of 51.34 per cent at a Kish
effective n of 51 and a band-by-building-type reweight retaining only 26.65 per
cent of register mass. All of those figures were computed on 90 pairs rather than
443 because of a NaN-handling defect in `10_matched_inflow.py`, and they are
SUPERSEDED by C2. Corrected on the true 443 pairs the band-only reweight is 29.18
per cent at a Kish effective n of 356 with complete register coverage, and the
band-by-building-type reweight is 36.92 per cent at an effective n of 118 covering
90.6 per cent of register mass. Both still move the rate up rather than down, so
the direction of the attack is unchanged. The claim that the pair population
over-represents the worst bands is withdrawn for band F, which sits at 2.71
against a register 2.68 per cent, and restated for band G alone, at 5.19 against
2.67 per cent.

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
  basis it uses. A one-month-inflow estimate carries total variance 63.5 times the
  binomial variance in England and Wales and 35.8 times in France, of which the
  between-month component alone is 62.5 and 34.8 times, so the Dutch Wilson
  interval, and the matched England and Wales and France intervals, understate the
  uncertainty about their registers in general by around eight-fold and six-fold
  respectively. About three tenths of the England and Wales between-month
  component is the secular trend of C1 rather than exchangeable noise, and the
  ratio is sensitive to the minimum-pair filter; both are reported at C1 and C8.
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

## Red-team corrections (`code/9x_redteam_fixes.py`, `results/redteam_fixes.json`)

The paper returned CLAIM_FAILS on seven material items. Every one of them is
reproduced below on the artefacts, and the claims that cannot be rescued are
withdrawn by name rather than softened. Nothing in this section is a literal:
every figure is recomputed by `code/9x_redteam_fixes.py` from
`data/processed/ew_pairs.parquet`, `data/processed/fr_pairs.parquet`,
`data/processed/nl_repeat_pairs_202607.csv` and the frozen results files.

### C1. The England and Wales monthly series trends. Finding 0's unbiasedness claim is withdrawn

Finding 0 and Section 5.9 read the 18.41-point basis effect as evidence that the
stock figure is unbiased and that the single-window design is what is noisy. That
is a claim about stationarity, and it is refuted by the paper's own monthly
series. Across the 144 qualifying England and Wales months the ordinary least
squares slope on month index is +0.1537 percentage points per month (Pearson r
0.533, t 7.51 on 142 degrees of freedom, p 6.0e-12; Spearman rho 0.520,
p 2.4e-11), a fitted rise of 21.98 points across the series. The fitted value at
the matched month is 45.20 per cent against a stock rate of 31.47, so 13.73 of the
18.41-point basis effect is trend and only 4.68 points is which month. The mean of
the last twelve qualifying months is 49.58 per cent against the matched month's
49.88, so the newest month is not a high draw from a stable distribution; it is
the current level. By year of second certificate the headline runs 19.62 per cent
(2020), 51.76 (2022), 27.46 (2024) and 56.91 (2026).

The two supporting arguments do not survive either. The stock rate is the
pair-weighted mean of the monthly rates by construction, so the fact that it
recomputes to 31.55 per cent over the qualifying months is an identity and not a
check. The median month equals the stock to 0.023 points in England and Wales but
misses by 5.27 points in France (median 22.68 against stock 17.41), so the
coincidence was never an argument. Detrending the series cuts the design effect
from 63.52 to 45.55 and the interval inflation from 7.97x to 6.75x, so roughly
three tenths of the between-month variance is secular movement rather than
exchangeable noise. Lag-1 autocorrelation is 0.712 in England and Wales and 0.536
in France, which is a further reason not to read the months as exchangeable draws.

WITHDRAWN: that the stock figure is unbiased; that the stock is the median month;
that the newest month sits high in the distribution. REPLACEMENT, which is a
stronger and more policy-relevant finding: the England and Wales disagreement rate
is non-stationary and has roughly doubled over fourteen years, so no single pooled
figure describes the register, and any register-wide reliability estimate has to
be dated. The identical test on France returns a slope of +0.063 points per month
at p 0.30, not significant, which is the demonstration that this test can fail;
the trend claim is therefore made for England and Wales only, and the French basis
effect is attributed to level shift and composition rather than to trend.

### C2. A computational defect put every Dutch quantity in Section 5.8 on 90 pairs

`code/10_matched_inflow.py` line 421 reads the Dutch pair panel with
`pd.read_csv(..., dtype=str)` and never fills NA, so blank Gebouwtype,
Gebouwsubtype and Gebruiksoppervlakte fields become NaN; the equality filter at
lines 429 to 430 then drops them because NaN does not equal NaN. The Dutch
headline inside that script is 90 pairs at 55.56 per cent, not the 443 pairs at
27.54 per cent that `09_nl_mutation_pairs.py` builds on in-memory strings and that
the manuscript reports. Recomputed on the true 443:

| quantity | published (90 pairs) | corrected (443 pairs) |
|---|---:|---:|
| band-only reweight | 51.34% at Kish n 51, 98.19% of register mass | 29.18% at Kish n 356, 100.0% of mass |
| band-by-building-type reweight | 48.37% at Kish n 23, 26.65% of mass | 36.92% at Kish n 118, 90.61% of mass |
| pair share in band F, against register 2.68% | 8.89% | 2.71% |
| pair share in band G, against register 2.67% | 13.33% | 5.19% |
| gap mix within 90 days | 95.56% | 93.68% |
| median gap | 15 days | 7 days |

WITHDRAWN: that the Dutch pair population over-represents band F. On the true
population F sits at the register share. The claim survives for band G alone, at
5.19 against 2.67 per cent, and is restated at that scope. WITHDRAWN: that the
band-by-building-type reweight is set aside because it retains only a quarter of
register mass; it retains 90.6 per cent, and the stated reason was an artefact of
the defect. Both corrected reweights still move the Dutch rate up, so the Dutch
least-favourable cut is unaffected in direction.

### C3. The least-favourable-cut rule, re-verified end to end

The published minima were taken over hand-picked candidate sets of two or three
elements, structurally different across the three registers, and they excluded
lower values the same pipeline computes. The rule is now applied as a mechanical
minimum over the full factorial of every dimension the pipeline varies, in two
tiers, with a stated defensibility floor of Kish effective n at least 200 and at
least 90 per cent of register mass covered.

Tier 1 holds the target population fixed and varies only how the same estimand is
measured: interval window, characteristics restriction, calculation-release
equality, selection reweighting, outcome scale and, on the matched basis,
observation window. Tier 2 restricts the population to a subgroup (transaction
type, tenure, dwelling kind, certificate status) and therefore measures a
different quantity, so it does not set the abstract number; its minimum is
computed under the same floors and printed beside the tier-1 number so that no
lower value is hidden. Dimensions a register cannot offer are recorded as such:
England and Wales publishes no calculation release and no assessor or scheme
identifier; France carries no transaction type on the open extract; the
Netherlands has one 29-day window in existence, no fabric or heating field, and no
transaction type.

| basis and register | published | tier 1 minimum | winning tier 1 cut | tier 2 minimum |
|---|---:|---:|---|---:|
| matched, England and Wales, 2026-06 | 44.67% | 44.12% | 1 to 365 days, tolerant fabric, band reweight | 31.51% |
| matched, France, 2026-06 | 28.90% | 28.24% | 1 to 365 days, strict, band reweight | 20.61% |
| matched, Netherlands | 27.43% | 24.15% | seven-category scale, unweighted | 23.43% |
| stock, England and Wales | 24.82% | 25.60% | 1 to 365 days, strict, band by property type | 22.86% |
| stock, France | 17.41% | 15.06% | 1 to 365 days, identical calculation release | 13.39% |

Two consequences. First, the published England and Wales stock figure of 24.82 per
cent was itself a tier-2 number, since it removes retrofit-programme
recertifications; under the restated rule the tier-1 figure is 25.60 per cent and
the tier-2 minimum is 22.86 per cent, and both are now reported. Second, the
window dimension is reported as a separate sensitivity rather than folded into the
cross-register table, because comparability requires one window per register:
moving England and Wales to 2025-06, the last complete month before the RdSAP 10
go-live, takes the tier-1 minimum to 34.23 per cent, and moving France to 2024-06,
the last complete month before the July 2024 adjustment, takes it to 17.13 per
cent. The Netherlands has no alternative window at any price, which is a property
of the register and not a choice.

Floors and flip shares under the same rule, tier 1: the assumption-free
towards-G share is 3.43 per cent in England and Wales, 3.02 in France and 1.58 in
the Netherlands on the seven-category scale, so the symmetric-noise floor is 6.86,
6.05 and 3.16 per cent, not the 7.0, 6.5 and 4.5 the abstract carried. The
proposed England and Wales band-C flip runs from a tier-1 minimum of 13.01 per
cent to a headline 14.32 (tier-2 minimum 10.72), and the French rental-ban range
runs 1.26 per cent at the G line to 5.45 per cent at the E line, not 1.4 to 6.8.

### C4. The French identical-calculation-release cut, and what Section 3.3 got wrong

`code/04_headline.py` computes `le2y_within_era_same_version_char_full_strict`,
the exact French analogue of the Dutch identical-release restriction: 100,415
pairs, 15.076 per cent disagreement (Wilson 14.86 to 15.30), towards A 12.05 per
cent, towards G 3.02, G-ban flip 1.260, F-ban 3.540, E-ban 5.459. It is 2.34
points below the headline and appears nowhere in the manuscript. It is now the
winning tier-1 cut on the French stock basis. Section 3.3's claim that only the
Netherlands publishes the calculation method and release is corrected: ADEME
publishes `version_dpe`, STAGE0.md records its range as 1.0 to 2.6 in the analysed
subset, and `03_fr_build.py` carries it. Two of the three registers publish a
calculation release; only England and Wales does not.

### C5. The Dutch scale is twelve categories and the Methods specify seven

`09_nl_mutation_pairs.py` and `10_matched_inflow.py` compute disagreement on the
twelve-category EP-Online scale A+++++ to G, while Methods 4.1 define a
seven-category A to G scale and a seven-by-seven matrix. Of the Dutch first
certificates 9.93 per cent carry an A-plus grade, and 15 of the 122 headline
disagreements are moves inside the A family that cannot exist on an A to G scale.
On the scale the Methods specify the Dutch headline is 24.15 per cent (Wilson
20.40 to 28.35) rather than 27.54, the existing-stock rung is 23.43 rather than
27.43, the towards-G share is 1.58 rather than 2.26 and the symmetric-noise floor
is 3.16 rather than 4.51. The E-or-worse flip is unchanged at 6.55 per cent and
the C-or-better flip at 7.22, because neither boundary falls inside the A family.
The seven-category figure is the one that belongs in the cross-register table; the
twelve-category figure is the native Dutch measurement and is kept as such.

### C6. No ordering is identified on the matched basis

On the published twelve-category scale the Netherlands and France differ by 3.84
points on 443 and 1,192 pairs: two-proportion z -1.50, p 0.134, with Wilson
intervals overlapping across 28.81 to 31.88. On the commensurable seven-category
scale the Netherlands does sit nominally below France (24.15 against 31.38,
z -2.85, p 0.0044), but that separation survives neither of the two uncertainty
sources the paper itself establishes. Carrying the England and Wales between-month
component of 11.93 points takes the Netherlands against France to z -0.27 and
England and Wales against the Netherlands to z 1.31. And within the Dutch window
the 443 pairs cluster hard on postcode: 169 pc4 clusters, intra-cluster
correlation 0.776, with postcode 3076 supplying 78 pairs on one survey date at
zero disagreement and postcode 6651 a further 61 at 1.64 per cent, so 31.4 per
cent of the Dutch headline is two bulk re-certification events. Dropping those two
postcodes takes the Dutch rate to 39.80 per cent, the unweighted mean of the 169
cluster rates is 44.80, pairs in clusters of two or fewer disagree at 46.75, and a
seeded postcode cluster bootstrap (4,000 replicates, seed 0) gives 17.21 to 44.02
per cent against the published Wilson 23.59 to 31.88.

WITHDRAWN: that the Netherlands is the lowest of the three registers on the
matched basis, and the register-design reading built on the inversion. The three
matched rates are reported as three single-window observations that the design
cannot rank. The test has power at these sample sizes, since it separates England
and Wales from both others at p below 1e-13 on the nominal interval, so the null
result is informative rather than merely underpowered.

### C7. The directional evidence for attack one, tested as a ratio

Section 5.2 states the asymmetry in percentage points, the towards-A share falling
from 44.11 to 27.99 while the towards-G share falls only from 5.24 to 3.48. In
counts the fabric rung retains 24.99 per cent of the upward mass and 26.15 per
cent of the downward mass, so the downward mass is retained slightly more, and the
A to G odds move only from 8.42 to 8.05. France is worse for the claim: at its
characteristics rung towards A is retained at 74.39 per cent and towards G at
77.07, odds 4.50 to 4.34. The one rung with a real directional effect is the
coarse-geometry rung, and it runs the other way, retaining 42.37 per cent of the
upward mass against 15.18 per cent of the downward mass and moving the odds from
3.02 to 8.42, which is evidence that the geometry match strips renovation-proof
downward mass rather than renovation.

WITHDRAWN: that the restriction removes disagreement asymmetrically, and that the
prior study's monotonicity identification survives directionally. The prior
identification is untested here, not confirmed. REPLACEMENT, and a test that can
fail: apply the identical restriction to zero-elapsed-time pairs, where
accumulated renovation is impossible by construction, and require the relative
reduction there to be materially smaller than on the short-interval pairs. England
and Wales gives 10.45 per cent relative reduction on same-day pairs against 37.79
on short-interval pairs, a ratio of 0.277, which passes. France gives 50.90 per
cent against 53.53, a ratio of 0.951, which fails: essentially the whole French
restriction effect reproduces where renovation cannot have occurred. The French
restricted rate is therefore reported as a lower bound of unknown construction,
and the renovation reading of the French surface match is withdrawn.

### C8. Referee corrections that are mechanically checkable

The interval restriction is applied to the lodgement gap in England and Wales and
to the establishment gap in France, not to the survey gap. On the headline
populations 96,860 of 207,217 England and Wales pairs (46.74 per cent) share an
inspection date and 3,635 have a negative survey gap; in France 97,810 of 117,624
(83.16 per cent) share a diagnostician visit date and 1,441 have a negative visit
gap. Section 5.5's statement that same-survey pairs never enter the headline is
false as written and is corrected. The direction is conservative: on the genuine
repeat-survey subsets the rate is 40.39 per cent in England and Wales (towards G
3.03) and 31.30 per cent in France (towards G 6.70), so the survey clock raises
both headlines and the reported figures remain the least favourable ones. The
estimand is now disclosed as a lodgement-clock quantity with the survey-clock
strata reported beside it.

The directional signature of the same-day pairs is a sorting artefact. The pair
builders sort by (uprn, day, insp_day, band, ...) and (key, day, vday, band), so
where the lodgement day and the survey day both tie, band ascending breaks the tie
and the better band is always placed first. Among the 121,331 England and Wales
same-day pairs with an identical inspection date the share moving towards A is
exactly 0.000000, and among the 208,537 French same-day pairs with an identical
visit date it is exactly 0.000000. Same-day pairs whose survey dates genuinely
differ run the other way: England and Wales 32.50 per cent towards A against 7.26
towards G, France 19.00 against 11.27. WITHDRAWN: that same-day pairs are
directionally net-worsening, and the caveat on phi in Sections 4.1 and 5.5 that
rests on that direction. The headline is unaffected, because it requires a
lodgement gap of at least one day, so band never breaks a tie inside it.

The Dutch release-boundary statistic was mislabelled. The 54.24 per cent figure is
computed on `r4b`, every pair with both certificates under any NTA 8800 release,
which is the pooled set. Partitioned: 738 cross-release pairs disagree at 68.29
per cent (Wilson 64.85 to 71.55) against 370 within a single release at 26.22
(21.99 to 30.93), a ratio of 2.61 rather than "roughly doubles". On the
seven-category scale it is 59.35 against 22.16 per cent. WITHDRAWN: the 54.2
against 27.5 formulation. The corrected contrast is sharper and strengthens the
register-design recommendation.

Methods 4.6 states 144 England and Wales months and 59 French months without
disclosing that the pipeline computes 171 and 61 and that two different
minimum-pair filters produce the difference, 500 pairs in England and Wales and
200 in France. Both filters are now stated, and the design effect is reported
across the filter: 46.88 at no filter, 49.56 at 200, 63.52 at 500 and 100.25 at
1,000 in England and Wales.

Three arithmetic corrections. The Dutch E-or-worse flip is 6.55 per cent, which is
6.5 at one decimal place; the published 6.6 came from double rounding. The 63.52
figure is the design effect, total over within; the ratio of the between-month
component to the binomial component is 62.52, and the abstract attributed the
first to the second. Table 3 and Table 6 printed 1.58 and 1.57 for the same French
G-ban flip of 0.01575; both now print 1.57.

## What the abstract can carry

On a matched one-month-inflow basis, the only basis on which all three registers
are comparable, the letter band changes with no recorded change to the dwelling on
49.9 per cent of 832 England and Wales pairs, 31.4 per cent of 1,192 French pairs
and 24.2 per cent of 443 Dutch pairs on the seven-band scale the Methods specify  [WITHDRAWN 2026-08-12 after the protocol-v2 run; not licensed, do not reinstate]
(27.5 per cent on the twelve-band scale the Dutch register publishes). The least
favourable specification cut in each register leaves 44.1, 28.2 and 24.2 per cent,
and the lowest subpopulation cut leaves 31.5, 20.6 and 23.4 per cent. Those three
rates are three single-window observations and the design cannot rank them: the
Netherlands and France are not distinguishable on the published scale (z -1.50,
p 0.13), and carrying the paper's own between-month component leaves nothing
distinguishable from anything. On the stock basis, which exists only in England
and Wales and France, the rate is 31.5 per cent on 207,217 England and Wales pairs
and 17.4 per cent on 117,624 French pairs, with least favourable specification
cuts of 25.6 and 15.1 per cent and lowest subpopulation cuts of 22.9 and 13.4 per
cent. The pre-specified renovation and selection attacks weaken the measurement
from a raw 51.5 per cent in England and Wales and 39.9 in France but do not
overturn it, leaving a renovation-proof symmetric-noise floor of at least 6.9 per
cent in England and Wales, 6.0 in France and 3.2 in the Netherlands. Weighted
agreement is substantial (quadratic kappa 0.82 in England and Wales, 0.89 in
France) because most disagreements are a single band, but the statutory thresholds
sit exactly between adjacent bands, so 13.0 to 14.3 per cent of these
no-recorded-change English repeats flip the proposed EPC C mandate, 1.3 to 5.5 per
cent flip a French rental-ban line and 6.5 per cent of Dutch pairs cross the
E-or-worse boundary. Two design facts constrain every one of those numbers and are
reported as findings rather than caveats. The England and Wales rate is
non-stationary, trending at +0.15 points a month over fourteen years, p 6.0e-12,
so no single pooled figure describes the register and a single one-month window
carries total variance 63.5 times its own binomial variance, of which the  [WITHDRAWN 2026-08-12 after the protocol-v2 run; not licensed, do not reinstate]
between-month component alone is 62.5 times.
And crossing an instrument-release boundary is the single largest disruptor
measured anywhere in the paper: in the Netherlands, where NTA 8800 is re-released
annually, 68.3 per cent of the 738 pairs that cross a release boundary change
letter against 26.2 per cent of the 370 that do not.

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

---

## Protocol-v2 adjudication and the envelope check (2026-08-06 and 2026-08-12)

Everything above this line is the v1 record and is retained as the working
account of what was computed. This section records what the protocol-v2
adversarial run and the subsequent envelope check changed, and it is the section
the manuscript and both letters are written against. The run record is
`attacks/V2-RUN.md`, the register is `attacks/ATTACK-REGISTER-V2.md`, the
withdrawn strings are `attacks/WITHDRAWN.txt` and the envelope is
`attacks/ENVELOPE-CHECK.md` with machine output at `code/v2/_envelope.json`.

### V1. Verdicts

Twelve claims, one attack each, each with a falsification condition fixed as a
number before any statistic was computed and each with a claim-false and a
claim-true control run first. Eleven of twelve passed the two-sided
admissibility gate. Tally: 5 SURVIVES, 1 WEAKENED, 5 OVERTURNED, 1 INADMISSIBLE.

| claim | subject | statistic | verdict |
|---|---|---|---|
| K1 | Dutch cross-release contrast | MH RR 1.1107, 95 per cent 0.8570 to 1.4393; pc4 cluster bootstrap 2.5th percentile 0.8102 | OVERTURNED |
| K2 | method breaks in E&W and France | calendar-restricted MH RR: E&W 1.0233 (lo 0.9918), France 1.1569 (lo 1.1180) | WEAKENED |
| K3 | E&W non-stationarity | standardised slope +0.2983 pp per month, HAC lag-12 0.2670 to 0.3297; France +0.0988, -0.0038 to 0.2015 | SURVIVES |
| K4 | the restricted rate as a bound | r = R_zero / R_short = 1.3545, dwelling bootstrap 1.2844 to 1.4249 | OVERTURNED |
| K5 | the least-favourable minimum | every enumerated tier-1 minimum below its reported value, largest shortfall 6.447 pp | OVERTURNED |
| K6 | the band-C line | C to D largest of six; excess exposure 3.4070 unweighted, 4.2874 reweighted | SURVIVES |
| K7 | one band deep, marginally inhomogeneous | Stuart-Maxwell 29,401.87 on 6 df, p below 1e-16; D to C over C to D 13.6974; one-band share 0.8683 | SURVIVES |
| K8 | the Dutch replay | not reportable, the attack's claim-true control is its own application | INADMISSIBLE |
| K9 | Scotland's absent repeats | constructed address key 1.7594 repeat dwellings per 1,000; published keys 0.0065 and 0.0067 | OVERTURNED |
| K10 | the French replacement key | 0 of 13,797 links resolve; 0 of 100 API probes in dpe03existant, 0 in dpe-france | SURVIVES |
| K11 | between-month variation | minimum ratio 6.3626 over the ten-cell grid | SURVIVES |
| K12 | the assessor identifier | twelve columns flagged across the two registers, none an assessor identifier | OVERTURNED |

Supporting detail carried into the manuscript. K1: 1,108 Dutch characteristics-identical
pairs, 738 exposed and 370 unexposed over 32 usable strata of 104, intra-cluster
correlation 0.776 on 169 postcode clusters, 31.4 per cent of the mass in two bulk
recertification events. K2: E&W crude cross-era RR 0.9991 on 222,029 pairs of which
14,812 cross-era, calendar-restricted n 89,708; France crude 2.0006 on 127,898 pairs
of which 10,274 cross-era, calendar-restricted n 47,745; the single RdSAP 10 boundary
diagnostic is 1,441 crossing pairs against 207,217 within-era at 1.1019 with a lower
bound of 1.0430. K3: 967 standardisation cells in E&W, 28 of 171 months clear the 80
per cent coverage floor at a median covered mass of 73.4 per cent; France 42 cells and
61 of 61 months. K4: relative reduction 0.5130 on the zero-elapsed-time population
against 0.3787 on the short-interval population, on 16,490 same-lodgement-day pairs of
which 4,596 are characteristics-identical. K5: shortfalls of 1.1872, 1.3318, 6.4470,
1.0218 and 2.2223 percentage points across the five register and basis combinations.
K7: 106,718 pairs with a strictly positive inspection-date gap under the hash-rebuilt
ordering, 15,300 D to C against 1,117 C to D, Bowker 31,186.51 on 20 df; the
order-randomising control returns Stuart-Maxwell p 0.8459 and a ratio of 0.9873. K9:
40 quarterly Scottish extracts, 2,635 repeat dwellings on 1,497,656 constructed keys,
about 0.18 per cent of address keys. K10: 4,006,193 rows joined, 3,857,497 distinct;
the control resolves 100 of 100. K11: between-month sd 10.10 pp against a mean
within-month sd of 1.59 pp at the minimum cell, 11.49 against 1.59 on the raw
unfiltered series, ratio 10.3332 at a 1,000-pair filter. K12: 93 E&W columns and 17
French columns profiled, 7 E&W columns excluded by the cardinality window.

### V2. The envelope over the derived specification space

Statistic: the same-dwelling band-disagreement rate on the accumulated stock of
consecutive repeat pairs, per register. Spaces derived by
`_shared-tools/candidate_space.py` v1.0 from `code/v2/a05_least_favourable.py`
and `code/9x_redteam_fixes.py`, both audited; ten varying constructs dismissed by
key with a written reason each. Reproduction at the base cell: 31.4699 per cent
on 207,217 E&W pairs and 17.4123 per cent on 117,624 French pairs, matching
`results/headline.json` to the digit.

| space | cells | base cell | star cells | star range | true minimum | true maximum |
|---|---:|---:|---:|---|---:|---:|
| England and Wales | 240 | 31.4699 | 13 | 24.0544 to 50.5849 | 22.3966 | 63.4738 |
| France | 270 | 17.4123 | 14 | 13.9905 to 37.4706 | 12.1637 | 63.4006 |

Winning cells. E&W minimum at `interval_1_90d; fabric_strict;
rental_second_cert_only; reweight_band`, n 24,983, Kish effective n 18,463;
E&W maximum at `interval_366_730d; no_characteristics_match;
marketed_sale_second_cert_only; unweighted`, n 73,936. France minimum at
`interval_1_90d; characteristics_plus_same_version; appartement_only;
unweighted`, n 70,760; France maximum at `interval_366_730d;
no_characteristics_match; maison_only; unweighted`, n 18,085. The star misses the
true minimum by 1.6578 points and the true maximum by 12.8889 points in England
and Wales, and by 1.8269 and 25.9300 points in France. All 240 E&W cells and 196
of 270 French cells clear the pipeline's own floors of a Kish effective n of 200
and 90 per cent register mass, and the floored extremes are the same four numbers
at the same four cells.

### V3. What the manuscript now carries, and what it does not

Carried: the base-cell rates of 31.47 and 17.41 per cent as descriptions of their
populations; the envelope of V2; the six adjacent-band flip shares of K6, C to D
14.32, D to E 11.79, E to F 3.92, B to C 3.90, A to B 0.92 and F to G 0.49 per
cent; the one-band share and marginal-homogeneity rejection of K7; the trend and
null of K3; the between-month grid of K11; the French replacement-key finding of
K10; and the French arm of K2 with the England and Wales arm reported as not
clearing. Agreement coefficients are carried only as the paradox in K7: unweighted
Cohen kappa 0.574 and 0.757, quadratic-weighted 0.822 and 0.891, Gwet AC1 0.641
and 0.802.

Not carried, and withdrawn from the abstract as well as the body: the Dutch leg
in its entirety, the Scottish comparison, the assessor-absence claim, the
restriction-as-renovation-filter reading and the bound built on it, the
least-favourable-cut figures, the symmetric-noise floor, every matched
one-month-inflow level, every cross-register ordering, and the design effect as a
headline number.
