# UK-22 RESULTS. The zombie queue: balance-sheet substance behind GB transmission connection queue capacity

All numbers below are computed by the numbered pipeline under `code/`, SEED=0, no network,
no wall-clock dependence: `01_ingest.py` (0.8s), `02_build_panel.py` (47.3s),
`03_headline.py` (0.4s), `04_attack.py` (1.0s), `05_supporting.py` (1.0s), and
`9x_redteam_fixes.py`, which holds the corrections forced by an adversarial verification
pass. Console logs are kept beside the scripts as `code/run_*.log`. Machine-readable output:
`results/ingest.json`, `results/panel.json`, `results/headline.json`, `results/attack.json`,
`results/supporting.json`, `results/redteam_fixes.json`.

READ THIS FIRST. Three claims carried by the earlier version of this file are WITHDRAWN,
not weakened. (1) The behavioural validation of the special-purpose-vehicle carve-out in
Finding 2. (2) The tier B positive result in Finding 6. (3) The survival of the exit
gradient within the three-to-five-year developer age band, which was an artefact of
measuring developer age at the end of the panel. Every one of them was driven by a single
developer, 548 UK INVESTMENT HOLDINGS LIMITED, which held twelve queue positions and lost
twelve of them in one interval. The withdrawals are implemented in place below and the
arithmetic is in the Red-team corrections section at the end.

Sources, all open and all hashed in `data/raw/MANIFEST.md` (the pipeline recomputes every
sha256 at ingest and all ten reconcile with the manifest): the NESO Transmission Entry
Capacity Register, seven dated snapshots from 2023-02-14 to 2026-07-17 (953 to 2,070
projects, 300.50 GW to 691.37 GW); the DESNZ Renewable Energy Planning Database, three
vintages (September 2021, 6,688 rows; Q3 2025, 13,524; Q1 2026, 14,316); and the shared
Companies House free company data snapshot (5,734,779 companies) plus the on-disk Gazette
event feed. Re-running `03_headline.py` and `04_attack.py` reproduces both JSON files
byte-identically.

---

## The statistic named to carry the abstract

Named before it was computed, as the G2 rule requires:

> ZOMBIE CAPACITY SHARE: the share of Great Britain's contracted transmission connection
> queue capacity, as at the NESO TEC Register of 17 July 2026, held by developer entities
> whose most recent Companies House accounts filing shows negligible balance-sheet
> substance (dormant, no accounts filed, micro-entity, or total-exemption-small).

The substance taxonomy is fixed on the Companies House `accounts_category` field:
Tier A, no substance (NO ACCOUNTS FILED, DORMANT); Tier B, minimal substance (MICRO ENTITY,
TOTAL EXEMPTION SMALL; the micro-entity thresholds are turnover of GBP 632k, balance-sheet
total of GBP 316k and ten employees); Tier C, substantive (everything else). Thin is
Tier A plus Tier B. Project capacity is the maximum of the register's cumulative-total
column per project, which is the full entry capacity once every staged increment has taken
effect.

## Finding 1 (headline). 15.52 per cent of the queue, 107.28 GW, sits behind an empty balance sheet

| quantity | value |
|---|---:|
| register total, 2026-07-17 | 691.37 GW across 2,070 projects |
| matched to Companies House | 670.53 GW (97.0 per cent), 2,001 projects (96.7 per cent) |
| unmatched residual | 20.84 GW (3.0 per cent), 69 projects |
| Tier A, dormant or no accounts filed | 60.37 GW |
| Tier B, micro-entity or small-exempt | 46.92 GW |
| THIN, Tier A plus Tier B | 107.28 GW |
| HEADLINE, share of the full register | 15.52 per cent |
| share of matched capacity only | 16.00 per cent |
| bounds from the unmatched residual | [15.52, 18.53] per cent |
| developer-cluster bootstrap, 2,000 reps | mean 15.54, 95 per cent [12.46, 18.99] |
| project-count share | 306/2,070 = 14.78 per cent, Wilson [13.32, 16.38] |

The register is a census at a date, so there is no sampling error in the usual sense. The
material uncertainty is concentration: one entity can hold many queue positions, so the
interval reported is a developer-cluster bootstrap, which asks how much the number moves if
a different draw of developers had entered. Thin capacity is held by 260 distinct entities
and the largest ten hold 28.34 GW, 26.4 per cent of the thin total.

That 26.4 per cent is concentration on the RAW measure, which this file says should never
be quoted alone, so it is the wrong statistic to leave standing. On the restated 51.43 GW
residual of Finding 2 the top ten of 132 entities hold 21.94 GW, 42.7 per cent, and the top
five hold 15.94 GW, 31.0 per cent. Concentration is worse after the carve-out than before
it: Apatura Battery Ltd 4.37 GW, KARI ENERGY LIMITED 4.00, ER PROJECT DEVELOPMENT CO
LIMITED 3.77, Old Rides Energy Storage Limited 2.00, GLEN EARRACH ENERGY LIMITED 1.80,
THEDDLETHORPE FLEXIBLE GENERATION LIMITED 1.50, SOUTH ENG FLEXIBLE GENERATION LIMITED 1.50,
SOUTH KENT ENERGY PARK LIMITED 1.00, NP SPV 43 LIMITED 1.00, HYDROSTOR UK LIMITED 1.00.

The number is not an artefact of the capacity definition or of capacity weighting. Using
the sum of the register's MW Increase / Decrease column instead of the maximum cumulative
total gives 106.95 GW of 609.63 GW, a HIGHER share of 17.54 per cent. Unweighted, 260 of
1,336 matched developer entities file thin accounts, 19.46 per cent. Restricting to the
live pipeline (everything not already Built) gives 107.01 GW of 611.77 GW, 17.49 per cent;
the full-register figure is the conservative one because already-connected plant is almost
entirely held by capitalised operators (thin share 0.3 per cent of the 79.60 GW Built).

Composition, by capacity:

| cut | GW | thin GW | thin share |
|---|---:|---:|---:|
| Scoping | 520.59 | 94.57 | 18.2 pc |
| Awaiting Consents | 48.91 | 9.25 | 18.9 pc |
| Consents Approved | 39.19 | 2.80 | 7.2 pc |
| Built | 79.60 | 0.28 | 0.3 pc |
| Energy Storage System (lead type) | 368.36 | 88.44 | 24.0 pc |
| Wind Onshore | 61.72 | 6.97 | 11.3 pc |
| Wind Offshore | 115.58 | 5.00 | 4.3 pc |
| CCGT | 69.52 | 3.38 | 4.9 pc |
| Nuclear | 29.76 | 0.00 | 0.0 pc |
| NGET | 513.40 | 72.88 | 14.2 pc |
| SPT | 82.75 | 19.58 | 23.7 pc |
| SHET | 91.04 | 14.82 | 16.3 pc |

The concentration in storage and in Scoping is the shape the policy debate assumes but has
never had measured.

## Finding 2 (the G2 attack, part 1). The special-purpose-vehicle confound cuts the headline roughly in half

The confound: a dormant or micro-entity filing is the ordinary legal form of a project SPV
owned by a well capitalised parent, so the statistic may measure corporate structure rather
than absence of capital. Verdict thresholds were fixed before the attacked values were
computed, on the programme's standard rule: SURVIVES at or above two thirds of the headline
(10.35 per cent), WEAKENED between one third and two thirds, OVERTURNED below one third
(5.17 per cent).

Group affiliation is detected from Companies House at three strengths.

| detector | what it flags | group-affiliated | residual standalone | share | ratio to H | verdict |
|---|---|---:|---:|---:|---:|---|
| strict | registered office shared with a capitalised or group filer, under the UK-1a concentration filter (address holds 50 companies or fewer) | 18.30 GW, 53 projects | 88.98 GW | 12.87 pc | 0.83 | SURVIVES |
| primary | strict, or a name stem (first token, or first two tokens, held by 2 to 500 companies register-wide) shared with a capitalised filer | 55.86 GW, 146 projects | 51.43 GW | 7.44 pc | 0.48 | WEAKENED |
| maximal | primary with the concentration filter switched off | 78.47 GW, 215 projects | 28.81 GW | 4.17 pc | 0.27 | OVERTURNED |

The verdict is taken on the primary detector, which is the version most favourable to the
critic short of absurdity: it deliberately over-flags, catching genuine families (SSE DE
SOLAR HOLDCO, nine positions and 5.40 GW, all dormant, inside the SSE group; LOW CARBON
SOLAR PARK 28; the four thin RPC ELMYA CARNATION vehicles) and also unrelated companies
that merely share a place name (SOUTHAMPTON ENERGY STORAGE is flagged because 269 companies
begin with SOUTHAMPTON and eighteen of those are capitalised filers). The maximal detector
is reported only
as a bound: it counts a company registered at 71-75 Shelton Street, an address holding
87,557 companies, as group-affiliated because a large filer also uses that hub, which is
exactly the UK-1a artefact this programme has already published on. The concentration
filter is the whole game here, and the sensitivity is monotone and large:

| address concentration filter | residual share |
|---|---:|
| 10 or fewer companies | 15.40 pc |
| 20 or fewer | 15.00 pc |
| 50 or fewer (as used) | 12.87 pc |
| 100 or fewer | 11.07 pc |
| 250 or fewer | 9.64 pc |
| 1,000 or fewer | 8.31 pc |

Developer-cluster bootstrap on the primary attacked statistic: mean 7.45 per cent, 95 per
cent interval [5.15, 10.13].

The raw and restated bootstrap intervals do not overlap ([12.46, 18.99] against [5.15,
10.13]). No inference is drawn from that: the two shares are nested statistics on the same
census, sharing a denominator exactly and differing in the numerator by a deterministic
carve-out, so non-overlap is not a test of any hypothesis and none is run. What can be said
without a test is arithmetic: the carve-out removes 55.86 GW, more than half the thin
total.

### The behavioural leg is WITHDRAWN

The earlier version of this finding argued that the carve-out was validated by behaviour:
if a thin filing were only the SPV legal form of a capitalised parent, thin entities would
behave in the queue like capitalised ones, and they appeared not to. Per-interval
queue-exit rates over the six snapshot intervals, now with the distinct-developer count
that should have been on the table from the start:

| group | at-risk project-intervals | exits | exit rate | Wilson 95 pc | exiting developers |
|---|---:|---:|---:|---|---:|
| substantive (Tier C) | 7,751 | 85 | 1.10 pc | [0.89, 1.35] | 63 of 1,047 |
| thin, group-affiliated | 411 | 6 | 1.46 pc | [0.67, 3.15] | 6 of 93 |
| thin, standalone | 479 | 17 | 3.55 pc | [2.23, 5.61] | 4 of 103 |
| unmatched | 1,090 | 21 | 1.93 pc | [1.26, 2.93] | 19 of 240 |

Only four developers exit in the thin-standalone arm, and 14 of its 17 exits are 548 UK
INVESTMENT HOLDINGS LIMITED, a MICRO ENTITY filer that held twelve queue positions at every
snapshot in which it appears, lost one position in each of the two earliest intervals, lost
all twelve in the 2025-07-24 to 2026-07-17 interval, and holds nothing in the current
register. The other three exits are one position each from CELTIC SEA OFFSHORE WIND FARM
LIMITED, CSE30 LIMITED and WRE Broomhill Limited.

| thin-standalone arm | at risk | exits | rate | rate ratio to Tier C | Fisher p |
|---|---:|---:|---:|---:|---:|
| as first computed | 479 | 17 | 3.55 pc | 3.24 | 7.3e-05 |
| excluding 548 UK INVESTMENT HOLDINGS | 419 | 3 | 0.72 pc | 0.65 | 0.63 |

Developer-level leave-one-out over all 103 holders in the arm: dropping any holder other
than 548 UK INVESTMENT HOLDINGS moves the rate ratio only within [3.28, 3.66]; dropping 548
UK INVESTMENT HOLDINGS moves it to 0.65. The full jackknife spans [0.65, 3.66], so one of
103 leave-one-out estimates carries the entire finding.

At the developer-cluster level, which is the level at which the observations are
independent, 4 of 103 thin-standalone developers lost any position (3.88 pc, Wilson [1.52,
9.56]) against 63 of 1,047 substantive developers (6.02 pc, Wilson [4.73, 7.62]) and 6 of
93 carved-out developers (6.45 pc, Wilson [2.99, 13.37]): rate ratio 0.65, Fisher p = 0.51,
MDE rate ratio 2.33. A developer-cluster bootstrap of the project-interval rate ratio,
which prices the concentration rather than removing it, gives mean 3.10 with 95 per cent
interval [0.18, 8.08], which covers 1.

The conditional cuts go the same way. Within Scoping, 17 on 429 (3.96 pc) against 1.43 pc;
excluding 548 UK INVESTMENT HOLDINGS, 3 on 369 (0.81 pc) against 1.43 pc, rate ratio 0.57,
p = 0.49. The age-band cut is treated in the Red-team corrections section, because the age
variable itself was measured at the wrong time.

The carved-out cell is a null and is now reported as one. 6 exits on 411 intervals from 6
developers, 1.46 pc, Wilson [0.67, 3.15], rate ratio 1.33, Fisher p = 0.46, MDE rate ratio
2.62. It can rule out only a difference of 2.62-fold or larger, so it is consistent both
with carved-out entities behaving exactly like capitalised filers and with their exiting at
two and a half times the capitalised rate. Non-distinguishability at that resolution is not
evidence of similarity and does not support the carve-out.

CONCLUSION ON THE BEHAVIOURAL LEG: WITHDRAWN. The queue-exit data neither validate nor
refute the carve-out. Three exits from three developers cannot distinguish anything. What
remains supporting the carve-out is the definitional argument that it removes entities for
which the register itself evidences a capitalised affiliate, and nothing else.

## Finding 3 (the G2 attack, part 2). The age confound does not explain the number, but it entangles with it

The confound: first accounts fall due 21 months after incorporation, so a recently
incorporated company mechanically has thin or absent accounts and the statistic may measure
how young the queue's entrants are. Thin developers are indeed much younger: mean 4.00
years against 11.38 years for substantive developers, at the project level.

Three tests, same thresholds:

| test | denominator | thin | share | ratio to H | verdict |
|---|---:|---:|---:|---:|---|
| developers incorporated 3 or more years before the snapshot | 564.70 GW, 1,786 projects | 64.35 GW | 11.39 pc | 0.73 | SURVIVES |
| developers incorporated 5 or more years before | 331.98 GW, 1,220 projects | 15.47 GW | 4.66 pc | 0.30 | OVERTURNED |
| direct standardisation of the 2026 band-specific shares to the February 2023 register's age-at-observation composition | 691.37 GW | n/a | 15.34 pc | 0.99 | SURVIVES |

The three-year test is the one that isolates the mechanism the confound actually names. A
company three years old has had first accounts due at 21 months and has filed at least
once; if it files dormant accounts it has affirmatively declared no significant accounting
transaction in the period. Within that population 11.39 per cent of capacity is still thin,
so the filing lifecycle does not generate the headline. The standardisation says the same
thing from the other direction: the February 2023 register was not materially more mature
than the 2026 one when each is measured at its own observation date (2023 weights: 8.8 per
cent under two years, 9.2 per cent two to three, 14.2 per cent three to five, 11.8 per cent
five to ten, 56.1 per cent ten or more), so reweighting moves the share from 15.52 to 15.34
per cent.

The five-year test is reported because it fails, and it fails for an informative reason
rather than a mechanical one. Age-band-specific thin shares in the 2026 register are 94.9
per cent below two years (21.93 GW), 26.4 per cent at two to three years (83.91 GW), 21.0
per cent at three to five (232.72 GW), 9.5 per cent at five to ten (144.86 GW) and 0.9 per
cent at ten or more (187.12 GW). Requiring five years of age removes 359 GW, essentially
all of the queue's growth, because that growth is the entrant wave. The February 2023
register's own zombie share, measured identically, was 2.42 per cent (7.28 GW of 300.50
GW). The queue did not become thin; the capacity added since 2023 arrived thin.

That is the honest limit of a cross-section: the substance signal and the entrant-cohort
signal are not separable here, and any claim of the form "unfunded entities crowd the
queue" is inseparable, on these data, from "the queue's new capacity is held by newly
incorporated vehicles". The behavioural gradient in Finding 2 was previously the only
evidence that distinguished them; it is withdrawn, so nothing in this file distinguishes
them. The three-year test and the standardisation remain and are measurement checks on the
capacity share, not evidence about behaviour.

## Finding 4. The restated headline, and the G2 outcome

Overall outcome: WEAKENED. The statistic survives, at roughly half its raw value, and must
be restated. Both attacks applied jointly (developers at least three years old with no
traceable capitalised affiliate) leave 32.20 GW of 564.70 GW, 5.70 per cent, ratio 0.37 to
the headline, which is above the overturn threshold of one third but not by much.

The three numbers a manuscript can carry, in descending order of defensibility:

1. 15.52 per cent (107.28 GW) of the 691.37 GW register is held by entities whose latest
   filing shows negligible balance-sheet substance. This is a measurement of the register
   and is true as stated; it is what the raw data says.
2. 7.44 per cent (51.43 GW) survives a carve-out of every entity with a traceable
   capitalised affiliate under the pre-specified primary detector, which is the detector
   the verdict rule uses.
3. 5.70 per cent (32.20 GW) survives that carve-out and a three-year incorporation
   requirement simultaneously; 4.17 per cent (28.81 GW) survives the maximal carve-out and
   crosses the pre-specified overturn boundary.

What changed at the verification pass is the basis for preferring 2 to 3. That basis was
the behavioural leg, which is now withdrawn, so the only argument for the primary detector
over the maximal one is definitional. Under the programme rule that the least favourable
cut is quoted, the abstract carries 4.17 per cent; 7.44 per cent is reported as the
pre-specified verdict figure rather than as a validated headline; 1 is never stated without
the SPV decomposition in the same sentence; and the honest description of what the
carve-out decision is worth is the range 4.17 to 12.87 per cent across the three detectors.

## Finding 5. Queue attrition is slow: 2.33 per cent of positions leave per year while the queue doubled

Snapshot diffing on the reconciled 15-character Salesforce project key recovers real exit
events across all six intervals.

| interval | at risk | exits | GW at risk | GW exited | exit rate | annualised |
|---|---:|---:|---:|---:|---:|---:|
| 2023-02-14 to 2023-12-08 | 953 | 18 | 300.50 | 3.54 | 1.89 pc | 2.32 pc |
| 2023-12-08 to 2024-06-01 | 1,421 | 14 | 482.79 | 6.66 | 0.99 pc | 2.03 pc |
| 2024-06-01 to 2024-10-02 | 1,689 | 22 | 587.56 | 12.39 | 1.30 pc | 3.82 pc |
| 2024-10-02 to 2024-12-25 | 1,755 | 19 | 601.13 | 11.94 | 1.08 pc | 4.62 pc |
| 2024-12-25 to 2025-07-24 | 1,832 | 29 | 626.13 | 5.21 | 1.58 pc | 2.72 pc |
| 2025-07-24 to 2026-07-17 | 2,081 | 27 | 703.20 | 11.07 | 1.30 pc | 1.32 pc |

The annualised column is now the compound transform 1 - (1 - h)^(1/years) that the methods
define, replacing the simple ratio h/years reported earlier. The largest change is 0.09
percentage points, on the shortest interval. The pooled hazard below was and remains a
person-time rate, exits over project-years at risk, which is what the methods define it as.

Over 3.42 years, 129 exits removed 50.82 GW. Pooled over 5,530 project-years the exit
hazard is 2.33 per cent per year, Wilson [1.97, 2.76]. The discrete-time survival of a
queue position falls only to 0.921 over the whole span. Against that, the register grew
from 300.50 GW to 691.37 GW. Exit is not what is happening to this queue; accumulation is.
By lead plant type the exit rate is 1.16 per cent per interval for Energy Storage Systems
(64 exits on 5,541), 0.76 per cent for Wind Onshore (13 on 1,709), 1.94 per cent for Wind
Offshore (15 on 775) and 3.26 per cent for standalone PV (7 on 215).

## Finding 6 (RQ3). The substance gradient in exit is undetermined at BOTH tiers

Queue exit by substance tier, pooled over the six intervals:

| tier | at risk | exits | exiting developers | rate | Wilson 95 pc | rate ratio | Fisher p | MDE rate ratio |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| A, no substance | 326 | 6 | 6 of 102 | 1.84 pc | [0.85, 3.96] | 1.68 | 0.184 | 2.83 |
| B, minimal | 564 | 17 | 4 of 94 | 3.01 pc | [1.89, 4.77] | 2.75 | 0.00046 | 2.37 |
| C, substantive | 7,751 | 85 | 63 of 1,047 | 1.10 pc | [0.89, 1.35] | 1.00 | n/a | n/a |
| unmatched | 1,090 | 21 | 19 of 240 | 1.93 pc | [1.26, 2.93] | 1.76 | n/a | 1.99 |

The earlier version of this finding called Tier B a clear positive result. That is
WITHDRAWN. Tier B's 17 exits come from four developers and 14 of them belong to 548 UK
INVESTMENT HOLDINGS LIMITED, whose accounts category is MICRO ENTITY; the other three are
one position each from GPC 1039 LIMITED, SECTION 31 SOLUTIONS LIMITED and WRE Broomhill
Limited. Excluding that holder leaves 3 exits on 504 project-intervals, 0.60 pc, against
Tier C's 1.10 pc: rate ratio 0.54, Fisher p = 0.37, MDE rate ratio 2.45. Tier B is not 2.75
times the substantive rate; on the data that remain it sits BELOW the substantive rate, and
the correct statement is that Tier B is a null at a resolution of 2.45-fold.

Tier A was already reported as a null and remains one: with 326 at-risk project-intervals
the design can only detect a rate ratio of 2.83 or larger at 80 per cent power, and the
observed 1.68 sits below that. Both tier nulls are uninformative about anything smaller
than a near-tripling of the exit rate, and neither is evidence that thin-filing developers
behave like capitalised ones.

The general lesson: 129 exit events on a register where one developer can hold twelve
positions and lose them together. Every exit-rate cell in this file now carries its
distinct-developer count, and no exit-rate cell should be read without one.

Progression rather than exit shows a much sharper gradient. Share of projects standing at a
consented-or-later stage in the current register: Tier A 6 of 162 (3.70 per cent), Tier B
13 of 144 (9.03 per cent), Tier C 456 of 1,695 (26.90 per cent). Thin-substance capacity is
not merely more likely to leave; it is overwhelmingly parked at the Scoping stage. The
unmatched group is 33 of 69 (47.83 per cent), which is a warning about that residual rather
than a finding: it contains large operators whose registered name does not normalise onto
the register (EGGBOROUGH POWER LIMITED, LYNEMOUTH POWER LIMITED, CORBY POWER LIMITED)
alongside numbered SPVs.

Every statement here is predictive, not causal, and the substance tier is measured from the
current Companies House snapshot and applied to earlier register snapshots, so the
classifier itself carries a look-ahead. That is stated wherever the gradient appears.

## Finding 7. Planning survival: a quarter of applications die, and death takes about as long as success

REPD Q1 2026, 14,029 spells with a dated planning application, censored at 2026-03-31:
2,334 dated attrition events, 2,915 operational events, 8,780 censored. Aalen-Johansen
cumulative incidence from the application date, competing risks:

| horizon | attrition | operational | still at risk |
|---|---:|---:|---:|
| 1 year | 8.7 pc | 4.9 pc | 10,679 |
| 2 years | 12.3 pc | 12.0 pc | 7,833 |
| 3 years | 13.7 pc | 16.4 pc | 5,580 |
| 5 years | 20.5 pc | 25.6 pc | 2,263 |
| 10 years | 25.5 pc | 40.6 pc | 759 |

At five years, by technology: Solar Photovoltaics (n=7,175) 15.6 per cent attrition against
25.1 per cent operational; Wind Onshore (n=2,650) 33.8 against 20.4; Battery (n=2,578) 18.2
against 11.1; Wind Offshore (n=96) 4.6 against 17.4. Onshore wind is the only large
technology that is more likely to die than to be built at five years.

Application-to-operational duration among the 2,915 that got there: median 2.04 years, p90
6.58 years, with wide technology dispersion (Solar 1.20 median and 2.44 p90 on n=1,334;
Wind Onshore 4.46 and 8.76 on n=767; Battery 3.07 and 5.65 on n=147).

## Finding 8 (RQ2). Gate 1 capacity is the thin capacity

The Gate column exists only in the current register, so this is a cross-section and carries
no before-and-after reading of the November 2025 reform.

| gate | projects | GW | thin GW | thin share | developer-cluster bootstrap | mean developer age |
|---|---:|---:|---:|---:|---|---:|
| Gate 1 | 707 | 275.24 | 59.70 | 21.7 pc | [16.0, 28.4] | 8.37 y |
| Gate 2 | 59 | 9.54 | 1.34 | 14.1 pc | not reported, 59 projects | 7.84 y |
| Unclassified | 1,304 | 406.59 | 46.24 | 11.4 pc | [8.8, 14.5] | 11.41 y |

Gate 1, the holding category for projects that have not met the milestone requirements,
carries almost twice the thin share of the unclassified remainder. The comparison now
carries uncertainty, as the cluster argument in Finding 1 requires: the developer-cluster
bootstrap of the difference over 2,000 replications gives 10.4 percentage points, 95 per
cent interval [4.3, 17.1], with 99.9 per cent of replications placing Gate 1 above the
unclassified capacity. On unweighted project counts, 151 of 707 Gate 1 projects are thin
against 147 of 1,304 unclassified, Fisher exact odds ratio 2.14, p = 2.6e-09. Gate 2 has 59
projects and 9.54 GW, far too few for the eight thin projects in it to support any
statement.

## Finding 9. The insolvency margin is real but too thin to carry weight

Six of 1,336 matched developers carry an insolvency or strike-off Companies House status,
holding 1.943 GW: Queequeg Renewables Ltd (Liquidation, 1.58 GW, total-exemption-full),
ENSO GREEN HOLDINGS G LIMITED (proposal to strike off, 0.12 GW, full accounts), JEPIPHANY
LIMITED (proposal to strike off, 0.09 GW), South Street BESS Limited (proposal to strike
off, 0.063 GW, dormant), UK RENFREWSHIRE 1 LTD (proposal to strike off, 0.050 GW, dormant),
ARL O09 LIMITED (administration, 0.040 GW). Two of the six file thin accounts. No matched
developer is Dissolved. Zero appear in the on-disk Gazette feed, which is a partial sample
of 55,716 events covering 33,347 companies, so that zero is a property of the feed and not
a finding. Six events cannot support a classifier statement of any kind and none is made.

---

## Provenance, caveats and known limits

Sample construction. The unit is a TEC project, keyed on the first fifteen characters of
the Salesforce record id, which reconciles the 2023 snapshots (15-character ids) with 2024
onwards (18-character ids). One row per project per snapshot, capacity being the maximum of
the cumulative-total column and status being the last-effective row's status. The 2026
register has two projects with a blank cumulative-total cell (Care Erskine BEGA, Danks Way
BESS); a documented fallback uses the larger of MW Connected and summed MW
Increase / Decrease, which adds 0.13 GW to the register total. The developer is the
register's Customer Name, matched to Companies House on an exact-normalised name join
(uppercase, punctuation stripped, ampersand expanded, legal-form suffixes canonicalised),
resolving ties in favour of an Active company and then the earliest incorporation.

Match quality. 1,336 of 1,386 unique developer names match (96.4 per cent), 2,001 of 2,070
projects (96.7 per cent) and 97.0 per cent of capacity. A seeded 100-entry sample (SEED=0)
matches at 96.0 per cent, reconciling with the Stage-0 figure of 97.0 per cent under a
different sampling frame. 80.5 per cent of matched developers have an energy, holding or
construction primary SIC, which is a false-positive check rather than a filter. Only 0.108
per cent of Companies House normalised names resolve to more than one company, so ambiguity
is not a material source of error. The exact-normalised join is deliberately conservative
and is a lower bound; a UK-1a-style fuzzy and address-assisted matcher would recover part
of the 20.84 GW residual, and that residual is heterogeneous, containing both large
operators and numbered SPVs.

The 96.4 per cent is NOT like-for-like with the 43.3 per cent that reference [5] reports
for the PJM queue, and must not be quoted as if it were. Ours is name-to-registry matching:
the entity named on the queue is found on the company register and its filing regime,
incorporation date and registered office are recovered. Theirs is vehicle-to-parent
resolution: which developer controls a given limited liability company, which no free bulk
register supplies in either jurisdiction. The comparable quantity here is the
group-affiliation detector, which finds a traceable capitalised affiliate for 1,392 of
2,001 matched projects (69.6 pc) and 146 of 306 thin projects (47.7 pc), and which is a
registry heuristic rather than an ownership graph.

The UK-1a artefact. 46.3 per cent of matched developers are registered at an address
holding more than fifty companies. No address-based statistic in this file is reported
without the registered-office concentration filter, and Finding 2 reports the full
sensitivity of the attack to that threshold precisely because the filter, not the data,
drives the answer.

Thin cells, restated at the level of the counterparty. Tier A queue exits: 6 events on 326
project-intervals from 6 of 102 developers (MDE rate ratio 2.83). Tier B: 17 on 564 from 4
of 94 developers, 14 of the 17 from one (MDE 2.37 as computed, 2.45 with that one removed).
Thin-standalone exits: 17 on 479 from 4 of 103 developers, 14 of the 17 from the same one.
Thin-group-affiliated exits: 6 on 411 from 6 of 93 developers (MDE 2.62). Gate 2: 59
projects, 8 of them thin. Insolvency statuses: 6 developers. Thin-standalone exits in the
5-plus age band, age measured at risk time: 1 on 88. Wind Offshore REPD spells: 96. None of
these supports a point estimate and none is used as one. The verification pass established
that project-interval denominators in this file were flattering single-company events into
population results, which is why the distinct-developer counts are now compulsory.

What the design cannot support. It cannot separate balance-sheet substance from entrant
cohort: the thin capacity and the post-2023 queue growth are the same capacity, and Finding
3 shows the five-year age restriction removes 359 GW and the result with it. It cannot date
a developer's substance at queue entry, because the Companies House snapshot is current
only; every substance classification applied to a 2023 or 2024 snapshot carries a
look-ahead, which biases the exit gradient in an unknown direction. It cannot support any
causal reading of the Gate 1 / Gate 2 reform, because the Gate column exists in exactly one
snapshot; the comparison in Finding 8 is a cross-section and is labelled as such. It cannot
measure developer death properly: the on-disk Gazette feed is a partial sample and returns
zero hits for this population, so the insolvency margin rests on Companies House
company_status alone, and the register-survival trap the programme documented in UK-1b is
therefore only half avoided. It cannot merge the two registers: the exact-name bridge from
TEC to REPD is 23.8 per cent on developer and 7.8 per cent on project name (Stage 0), so
they are treated as two independent survival panels, and no statistic in this file crosses
them.

Coverage gaps. The TEC series begins on 2023-02-14; queue history before that date is not
on disk and the pre-2023 queue is unobserved. Exits are interval-censored between snapshots
whose spacing ranges from 0.23 to 0.98 years, so the annualised hazards in Finding 5 vary
partly with spacing and the pooled 2.33 per cent per year is the figure to quote. A queue
exit in this measurement is a project disappearing from the register, which pools
withdrawal, termination, and any administrative re-identification of a project under a new
record id; no re-identification check was possible for the 2023 snapshots, which lack a
project-number column. REPD attrition is undercounted by 224 rows that carry an
attrition status with no dated attrition event; these are treated as censored. Only three
REPD vintages are on disk, so the planning-survival results use the transition dates
embedded in the Q1 2026 extract rather than a stacked vintage history.

Licences. REPD under the Open Government Licence v3.0; TEC Register under the NESO Data
Portal open terms; Companies House and Gazette under the Open Government Licence. No
account, wall or CAPTCHA was involved at any point; every file is a direct open download.

---

## Red-team corrections

An adversarial verification pass checked 62 claims in this file and the manuscript and
returned CLAIM_FAILS. Everything below is computed by `code/9x_redteam_fixes.py` (SEED=0,
no network) and written to `results/redteam_fixes.json`. The findings are implemented in
place above; this section is the audit trail.

### M1. The carve-out's behavioural validation is one company. WITHDRAWN

Thin-standalone arm, 479 project-intervals, 17 exits, four distinct exiting developers of
103 at risk. 548 UK INVESTMENT HOLDINGS LIMITED (MICRO ENTITY, Active, 12 queue positions,
registered at an address holding 450 companies so not group-flagged) supplies 14 of the 17:
1 exit in the 2023-12-08 interval, 1 in 2024-06-01, and 12 in 2025-07-24. It holds no
position in the current register. The other three exits are one each from CELTIC SEA
OFFSHORE WIND FARM LIMITED, CSE30 LIMITED and WRE Broomhill Limited.

| cut | at risk | exits | rate | rate ratio to Tier C | Fisher p |
|---|---:|---:|---:|---:|---:|
| as published | 479 | 17 | 3.55 pc | 3.24 | 7.3e-05 |
| excluding 548 UK INVESTMENT HOLDINGS | 419 | 3 | 0.72 pc | 0.65 | 0.63 |

Developer-level leave-one-out, twelve largest holders: dropping APATURA BATTERY gives rate
ratio 3.66 (p = 1.7e-05), ER PROJECT DEVELOPMENT CO 3.59 (2.1e-05), KARI ENERGY 3.32
(5.4e-05), and every other holder in the top twelve 3.28 (6.3e-05). Dropping 548 UK
INVESTMENT HOLDINGS gives 0.65 (p = 0.63). Full jackknife over all 103 holders: rate ratio
spans [0.65, 3.66].

Developer-cluster restatement, one row per developer, outcome = lost any position:

| group | developers | with an exit | rate | Wilson 95 pc |
|---|---:|---:|---:|---|
| substantive (Tier C) | 1,047 | 63 | 6.02 pc | [4.73, 7.62] |
| thin, group-affiliated | 93 | 6 | 6.45 pc | [2.99, 13.37] |
| thin, standalone | 103 | 4 | 3.88 pc | [1.52, 9.56] |

Standalone against substantive at the developer level: rate ratio 0.65, Fisher p = 0.51,
MDE rate ratio 2.33. Developer-cluster bootstrap of the project-interval rate ratio, 2,000
replications: mean 3.10, 95 per cent [0.18, 8.08], covering 1, with 29.1 per cent of
replications below 1.

Status-conditional cut, Scoping only: as published 17 on 429 (3.96 pc) against 70 on 4,898
(1.43 pc), rate ratio 2.77, p = 4.6e-04; excluding 548 UK INVESTMENT HOLDINGS, 3 on 369
(0.81 pc) against 1.43 pc, rate ratio 0.57, p = 0.49.

VERDICT: nothing survives. The sentence "the carve-out is behaviourally validated" is
withdrawn from the abstract, Section 1, Section 5.4, Section 5.6, Section 6.1, Section 6.3
and Section 7 of the manuscript and from Findings 2, 3 and 4 of this file.

### M2. The Tier B result inverts when that company is removed. WITHDRAWN

| Tier B | at risk | exits | rate | rate ratio to Tier C | Fisher p | MDE rate ratio |
|---|---:|---:|---:|---:|---:|---:|
| as published | 564 | 17 | 3.01 pc | 2.75 | 4.6e-04 | 2.37 |
| excluding 548 UK INVESTMENT HOLDINGS | 504 | 3 | 0.60 pc | 0.54 | 0.37 | 2.45 |

Tier B's 17 exits come from four developers: 548 UK INVESTMENT HOLDINGS 14, GPC 1039
LIMITED 1, SECTION 31 SOLUTIONS LIMITED 1, WRE Broomhill Limited 1. Tier B is a null at a
resolution of 2.45-fold, not a positive result.

### M3. The age control was measured at the wrong time, and correcting it reverses the finding

`02_build_panel.py` line 125 sets `age_yrs` from the fixed `AS_AT` of 2026-07-17 for every
snapshot row, and `04_attack.py` line 199 bands the pooled 2023-2026 risk set on it, so the
published age bands are age at the end of the panel. Recomputing age at the start of each
at-risk interval reclassifies 3,155 of 9,731 risk-set rows.

| band | as published (end of panel) | corrected (at risk time) |
|---|---|---|
| under 3, substantive | 4 on 177, 2.26 pc | 13 on 1,448, 0.90 pc |
| under 3, thin standalone | 1 on 48, 2.08 pc | 15 on 298, 5.03 pc |
| 3 to 5, substantive | 9 on 1,329, 0.68 pc | 11 on 1,544, 0.71 pc |
| 3 to 5, thin standalone | 15 on 279, 5.38 pc | 1 on 93, 1.08 pc |
| 5 plus, substantive | 72 on 6,245, 1.15 pc | 61 on 4,759, 1.28 pc |
| 5 plus, thin standalone | 1 on 152, 0.66 pc | 1 on 88, 1.14 pc |

Corrected tests: under 3, rate ratio 5.61, p = 9.7e-06, but excluding 548 UK INVESTMENT
HOLDINGS 1 on 238 (0.42 pc), rate ratio 0.47, p = 0.71. 3 to 5, rate ratio 1.51, p = 0.51,
one exit. 5 plus, rate ratio 0.89, p = 1.00, one exit.

The published claim that the gradient is stronger within the three-to-five-year band (0.68
against 5.38 pc) is an artefact of the misdated age variable. Correcting it moves the 15
exits into the under-three band, where they are 548 UK INVESTMENT HOLDINGS positions, and
the under-three band is precisely the band in which the filing-lifecycle confound is not
controlled. The claim is WITHDRAWN. The direct standardisation of Finding 3 is unaffected,
because it already uses age at each snapshot's own observation date on both sides; the
methods text has been corrected to say what the code does and to record where age is
measured at risk time.

### M4. The carved-out null now carries its MDE

Carved-out cell: 6 exits on 411 project-intervals from 6 of 93 developers, 1.46 pc, Wilson
[0.67, 3.15], against a substantive baseline of 85 on 7,751, 1.10 pc. Rate ratio 1.33,
Fisher p = 0.46, minimum detectable rate ratio 2.62 at alpha 0.05 and 80 per cent power by
the bisection of the methods. The cell can rule out only a 2.62-fold or larger difference.
The abstract no longer reads non-distinguishability as confirmation.

### Confirmed minors

m5. The annualised per-interval hazard is now the compound transform the methods define,
1 - (1 - h)^(1/years), replacing the simple ratio h/years that the code computed: 2.32,
2.03, 3.82, 4.62, 2.72, 1.32 per cent against the published 2.32, 2.04, 3.87, 4.71, 2.74,
1.32. The pooled 2.33 per cent per year is a person-time rate and was always computed as
the methods define it.

m6. Concentration is now reported on the restated residual as well as on the raw measure.
Raw: top ten of 260 entities hold 28.34 GW, 26.4 pc of 107.28 GW. Restated: top ten of 132
entities hold 21.94 GW, 42.7 pc of 51.43 GW; top five hold 15.94 GW, 31.0 pc. The carve-out
makes the numerator more concentrated, not less, and that belongs in the paper.

m7. The Gate 1 against unclassified comparison now carries uncertainty. Gate 1 21.7 pc,
developer-cluster bootstrap [16.0, 28.4]; unclassified 11.4 pc, [8.8, 14.5]; difference
10.4 points, [4.3, 17.1], with 99.9 pc of replications above zero. Project counts: 151 of
707 against 147 of 1,304, Fisher odds ratio 2.14, p = 2.6e-09.

m8. The 96.4 pc name-resolution figure is not like-for-like with the 43.3 pc US comparator,
which is SPV-to-parent resolution. The comparable quantity here is the group-affiliation
detector: 1,392 of 2,001 matched projects (69.6 pc) and 146 of 306 thin projects (47.7 pc).
The manuscript now states the distinction in Section 1, Section 2.6, the abstract and the
conclusion.

m9. The claim in Finding 2 that the raw and restated bootstrap intervals are "statistically
distinguishable" because they do not overlap is deleted. They are nested statistics on the
same census with a shared denominator and numerators differing by a deterministic carve-out.
No test is run and none is available.

### Where the verifier was wrong

Two points. First, the file and line attribution on M3 is wrong: `age_yrs` is set at
`02_build_panel.py` line 125, not `common.py` line 125, which only defines the `AS_AT`
constant. The substance of the finding is correct. Second, M3 asserts that Methods Section
4.6 "states the opposite of what the code does". Section 4.6 describes the direct
standardisation, and for that calculation the code is correct: the 2023 reference weights
use age at 2023-02-14 and the 2026 rates use age at 2026-07-17, both age at observation.
The misdated variable is in the behavioural leg of Section 5.4, which Section 4.6 did not
describe at all. Section 4.6 has been extended to record where age is measured at risk
time rather than corrected for an error it did not contain.

Everything else the verifier reported on these points reconciles exactly, including the
3/504 = 0.60 per cent tier B restatement, the rate ratio of 0.54, the Fisher p of 0.37, the
42.7 per cent top-ten share of the restated residual, and the count of 14 exits from one
developer with 12 in a single interval.
