# UK-22 RESULTS. The zombie queue: balance-sheet substance behind GB transmission connection queue capacity

All numbers below are computed by the numbered pipeline under `code/`, SEED=0, no network,
no wall-clock dependence: `01_ingest.py` (0.8s), `02_build_panel.py` (47.3s),
`03_headline.py` (0.4s), `04_attack.py` (1.0s), `05_supporting.py` (1.0s). Console logs are
kept beside the scripts as `code/run_*.log`. Machine-readable output:
`results/ingest.json`, `results/panel.json`, `results/headline.json`, `results/attack.json`,
`results/supporting.json`.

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

The attack lands on the measurement, so the behavioural leg decides whether the carve-out
is substantively right. If a thin filing were only the SPV legal form of a capitalised
parent, thin entities would behave in the queue like capitalised ones. They do not.
Per-interval queue-exit rates over the six snapshot intervals:

| group | at-risk project-intervals | exits | exit rate | Wilson 95 pc |
|---|---:|---:|---:|---|
| substantive (Tier C) | 7,751 | 85 | 1.10 pc | [0.89, 1.35] |
| thin, group-affiliated | 411 | 6 | 1.46 pc | [0.67, 3.15] |
| thin, standalone | 479 | 17 | 3.55 pc | [2.23, 5.61] |
| unmatched | 1,090 | 21 | 1.93 pc | [1.26, 2.93] |

Thin-standalone positions leave the queue at 3.24 times the substantive rate (Fisher exact
odds ratio 3.32, p = 7.3e-05, against a minimum detectable rate ratio of 2.49 at 80 per
cent power); thin but group-affiliated positions leave at only 1.33 times, and their
interval covers the substantive rate. The carve-out is therefore doing real work rather
than removing arbitrary capacity: the entities the detector calls SPVs of capitalised
groups behave like capitalised developers, and the residual does not. The gradient is not a
proxy for project youth or for early stage. Within the 3-to-5-year age band it is stronger
(substantive 9 exits on 1,329, 0.68 per cent; thin-standalone 15 on 279, 5.38 per cent) and
within Scoping status it persists (70 on 4,898, 1.43 per cent, against 17 on 429, 3.96 per
cent). In the 5-plus band the thin-standalone cell has one exit on 152 intervals and
carries no information.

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
incorporated vehicles". The behavioural gradient in Finding 2 is the only evidence that
distinguishes them, and it does so only within the three-to-five-year band.

## Finding 4. The restated headline, and the G2 outcome

Overall outcome: WEAKENED. The statistic survives, at roughly half its raw value, and must
be restated. Both attacks applied jointly (developers at least three years old with no
traceable capitalised affiliate) leave 32.20 GW of 564.70 GW, 5.70 per cent, ratio 0.37 to
the headline, which is above the overturn threshold of one third but not by much.

The three numbers a manuscript can carry, in descending order of defensibility:

1. 15.52 per cent (107.28 GW) of the 691.37 GW register is held by entities whose latest
   filing shows negligible balance-sheet substance. This is a measurement of the register
   and is true as stated; it is what the raw data says.
2. 7.44 per cent (51.43 GW) survives a generous carve-out of every entity with a traceable
   capitalised affiliate, and the entities carved out demonstrably behave differently in
   the queue.
3. 5.70 per cent (32.20 GW) survives that carve-out and a three-year incorporation
   requirement simultaneously.

The recommendation to G3 is to lead on 2, with 1 as the raw measurement and 3 as the floor,
and never to state 1 without the SPV decomposition in the same sentence. Leading on 1 alone
is the failure mode this gate exists to prevent.

## Finding 5. Queue attrition is slow: 2.33 per cent of positions leave per year while the queue doubled

Snapshot diffing on the reconciled 15-character Salesforce project key recovers real exit
events across all six intervals.

| interval | at risk | exits | GW at risk | GW exited | exit rate | annualised |
|---|---:|---:|---:|---:|---:|---:|
| 2023-02-14 to 2023-12-08 | 953 | 18 | 300.50 | 3.54 | 1.89 pc | 2.32 pc |
| 2023-12-08 to 2024-06-01 | 1,421 | 14 | 482.79 | 6.66 | 0.99 pc | 2.04 pc |
| 2024-06-01 to 2024-10-02 | 1,689 | 22 | 587.56 | 12.39 | 1.30 pc | 3.87 pc |
| 2024-10-02 to 2024-12-25 | 1,755 | 19 | 601.13 | 11.94 | 1.08 pc | 4.71 pc |
| 2024-12-25 to 2025-07-24 | 1,832 | 29 | 626.13 | 5.21 | 1.58 pc | 2.74 pc |
| 2025-07-24 to 2026-07-17 | 2,081 | 27 | 703.20 | 11.07 | 1.30 pc | 1.32 pc |

Over 3.42 years, 129 exits removed 50.82 GW. Pooled over 5,530 project-years the exit
hazard is 2.33 per cent per year, Wilson [1.97, 2.76]. The discrete-time survival of a
queue position falls only to 0.921 over the whole span. Against that, the register grew
from 300.50 GW to 691.37 GW. Exit is not what is happening to this queue; accumulation is.
By lead plant type the exit rate is 1.16 per cent per interval for Energy Storage Systems
(64 exits on 5,541), 0.76 per cent for Wind Onshore (13 on 1,709), 1.94 per cent for Wind
Offshore (15 on 775) and 3.26 per cent for standalone PV (7 on 215).

## Finding 6 (RQ3). The substance gradient in exit is real at Tier B and undetermined at Tier A

Queue exit by substance tier, pooled over the six intervals:

| tier | at risk | exits | rate | Wilson 95 pc | rate ratio | Fisher p | MDE rate ratio |
|---|---:|---:|---:|---|---:|---:|---:|
| A, no substance | 326 | 6 | 1.84 pc | [0.85, 3.96] | 1.68 | 0.184 | 2.83 |
| B, minimal | 564 | 17 | 3.01 pc | [1.89, 4.77] | 2.75 | 0.00046 | 2.37 |
| C, substantive | 7,751 | 85 | 1.10 pc | [0.89, 1.35] | 1.00 | n/a | n/a |
| unmatched | 1,090 | 21 | 1.93 pc | [1.26, 2.93] | 1.76 | n/a | 1.99 |

Tier B is a clear positive result. Tier A is a null at this sample size and is reported as
one: with 326 at-risk project-intervals the design can only detect a rate ratio of 2.83 or
larger at 80 per cent power, and the observed 1.68 sits below that. The Tier A null is
therefore uninformative about anything smaller than a near-tripling of the exit rate, not
evidence that dormant developers behave like capitalised ones.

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

| gate | projects | GW | thin GW | thin share | mean developer age |
|---|---:|---:|---:|---:|---:|
| Gate 1 | 707 | 275.24 | 59.70 | 21.7 pc | 8.37 y |
| Gate 2 | 59 | 9.54 | 1.34 | 14.1 pc | 7.84 y |
| Unclassified | 1,304 | 406.59 | 46.24 | 11.4 pc | 11.41 y |

Gate 1, the holding category for projects that have not met the milestone requirements,
carries almost twice the thin share of the unclassified remainder. Gate 2 has 59 projects
and 9.54 GW, far too few for the eight thin projects in it to support any statement.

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

The UK-1a artefact. 46.3 per cent of matched developers are registered at an address
holding more than fifty companies. No address-based statistic in this file is reported
without the registered-office concentration filter, and Finding 2 reports the full
sensitivity of the attack to that threshold precisely because the filter, not the data,
drives the answer.

Thin cells. Tier A queue exits: 6 events on 326 project-intervals (MDE rate ratio 2.83).
Thin-standalone exits: 17 on 479. Thin-group-affiliated exits: 6 on 411. Gate 2: 59
projects, 8 of them thin. Insolvency statuses: 6 developers. Thin-standalone exits in the
5-plus age band: 1 on 152. Wind Offshore REPD spells: 96. None of these supports a point
estimate and none is used as one.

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
