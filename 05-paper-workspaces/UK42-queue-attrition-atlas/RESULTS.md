# UK-42 RESULTS - a three-register attrition atlas and a recording warning

Rebuilt 13 August 2026 after the adversarial protocol v2 run recorded in
`attacks/V2-RUN.md` and the envelope check recorded in
`attacks/ENVELOPE-CHECK.md`. This file replaces an earlier version that carried
a cross-design attrition ratio as its headline. That headline is gone. What
follows is the certified claim set, the descriptive atlas, and the two
measurement findings that survived attack.

All numbers are computed by the pipeline in `code/` on real downloaded data
(provenance in `data/raw/MANIFEST.md`). SEED=0, deterministic, no resampling in
any figure below. Scripts, in order: `01_us_panel.py` (LBNL request-level
panel), `02_ie_panel.py` (EirGrid ECP-2.2 batch statuses and contracted-list
linkage), `03_gb_panel.py` (the UK-22 TEC snapshot panel consumed, not rebuilt),
`04_coding_crosswalk.py` (institutional coding table and definitional
crosswalk), `05_headline_attacks.py` (rewritten 13 August 2026: the descriptive
atlas and the recording diagnostic, with no verdict word attached to any row).
Adversarial scripts under `code/v2/`; the envelope check at
`code/v2/envelope_check.py`. Machine-readable outputs under `results/`, the
printed run in `results/g2_run.log`.

---

## What this paper claims, and what it does not

Five claims went into the adversarial register. Two survived, two were
overturned, and one could not be tested.

| claim | subject | attack | outcome |
|---|---|---|---|
| C1 | the never-committed stratum is a real distinction | A1 | OVERTURNED |
| C2 | the date-complete footprint is not a selected subpopulation | A2 | SURVIVES |
| C3 | the cross-design ratio is non-identified in a two-sided sense | A3 | OVERTURNED |
| C4 | the released crosswalk is true of the registers as delivered | A4 | SURVIVES |
| C5 | the British exit rate is not a snapshot artefact | A5 | UNTESTED |

The paper that remains is a descriptive atlas of three connection-queue
registers, a released crosswalk and coding table, and a warning that one of the
three registers does not record the field on which the whole cross-jurisdiction
comparison was built. It contains no inferential result about queue design and
makes no causal claim.

## Finding 1 - the United States agreement date is not recorded well enough to carry a stratum statistic

The commitment flag in the LBNL register is the presence of an
interconnection-agreement date. Its recording failure can be measured directly,
because commercial operation is a known-positive class: a project in operation
necessarily executed an agreement, so a missing date on such a row is a
recording failure and nothing else.

Of the 4,191 rows of the 2000 to 2020 Generation cohort in commercial
operation, 56.91 per cent carry no agreement date. The failure is severe and
strongly regional: SPP 1.0000, Southeast 0.9604, PJM 0.8395, NYISO 0.8259,
ISO-NE 0.5856, West 0.5055, CAISO 0.1638, ERCOT 0.1111, MISO 0.0688.

Under the registered flag, 0.8234 of the cohort carries no agreement date;
0.7881 of that stratum is withdrawn and 0.3386 of the complement is withdrawn.
Correcting the flag within region at the region's own known-positive failure
rate, SEED=0, moves those three quantities to 0.2959, 0.8404 and 0.6533
(`attacks/V2-RUN.md` A1, `results/v2/a1.json`). A quantity that moves from
0.8234 to 0.2959 under a correction estimated from the register's own
known-positive class is not a population statistic. A1's registered threshold
was a missing-date share above 0.20 and it cleared it by a factor of nearly
three.

Both of A1's controls passed before the real result was admitted: blanking the
agreement date on a random 40 per cent of rows that carry it returned a missing
share of 0.7516 and the required OVERTURNED verdict, and repairing every
operational row returned 0.0000 and the required SURVIVES verdict. Amendment 1
added a differential control, blanking 650 of the 2,602 non-withdrawn rows that
carry the date, which returned 0.6762 and the required OVERTURNED.

Consequence, and it is carried at the point of use throughout the manuscript
rather than in a limitations section: every rate this pipeline measures forward
from the agreement date, and every statistic computed over either commitment
stratum, inherits this caveat.

## Finding 2 - the date-complete footprint is not a selection on withdrawal propensity

Every timed United States figure is quoted on CAISO, PJM, ISO-NE and MISO,
where the withdrawal date is recorded on 93 per cent or more of withdrawn rows.
Status, unlike date, is complete in every region, so the lifetime status share
tests whether that footprint restriction also selects on the outcome.

Inside the footprint the lifetime withdrawn share is 0.7125 on 11,079 rows;
outside it is 0.7049 on 11,200 rows. The difference is 0.0076, against a
registered SURVIVES band of at most 0.0200 in absolute value. On the capacity
basis the two shares are 0.7645 and 0.7409, a difference of 0.0236, which the
register does not adjudicate on and which is reported here without a verdict.

The claim-false control, a mask built from the data as the four regions with
the highest lifetime withdrawn share, returned a difference of 0.0703 and the
required OVERTURNED. The claim-true control, a random mask of the same size,
returned 0.0065 and the required SURVIVES.

## Finding 3 - the released crosswalk is true of the registers as delivered

The crosswalk's decisive row is that Great Britain has no explicit exit status.
Scanning every string column of every register for a nine-term exit lexicon
(withdraw, terminat, cancel, laps, remov, expire, relinquish, surrender,
revoke), 0 of the 11,801 project-snapshot rows of the consumed TEC panel match
any term in any of its 10 string columns. The Irish restatement carries exactly
five statuses, Contracted, Energised, Lapsed, Live and Removed. The United
States register carries exactly the four documented status values, active,
operational, suspended and withdrawn, after the unknown residual is dropped.

Three controls passed. Substituting the United States panel into the British
slot puts a lexicon term on 0.6352 of rows. Replacing every British string cell
with a neutral token gives 0.0000. Amendment 1's threshold-level control, one
added column carrying the token Terminated on 118 of 11,801 rows, gives 0.0100
against a threshold of 0.0050, so the scanner does read every string column
including one it has never seen.

## Finding 4 - the cross-design ratio is a property of the cut

The earlier draft reported a cross-design attrition ratio and a cut that most
preserves the gap. Both are withdrawn. Two independent exercises establish that
the ratio cannot carry a claim in either direction.

A3, registered before it was run, enumerated a grid from the panel builder and
the data: two bases, eleven footprints, two stages, seventeen technologies,
eight horizons and two Irish exit definitions, 5,216 cells after the registered
retention rule, of which 1,760 are stage-matched. Of those, 710 breach the
claim that every stage-matched interval contains one: 402 have an interval
lower bound strictly above 1.00 and 308 have an upper bound strictly below
1.00. Stage-matched point ratios run from 0.0000 to 15.8868. The winning cut,
printed by the script and not chosen by hand, is footprint MISO, stage from
signed agreement, technology Other, horizon 1.0 years, capacity basis, strict
Irish definition, with a United States denominator of 90, rates 0.9805 against
0.0617, ratio 15.8868 and interval 4.0739 to 50.1656. On the project basis
alone, 323 of 880 stage-matched cells breach.

The envelope check evaluates the same ratio over the product space the
pipeline's own source carries: six dimensions, 576 cells, all admissible, all
evaluated. The published cut of 1.6626 reproduces exactly, component by
component, before any enumeration is trusted. Over the whole product the ratio
runs from 0.0000, at D_horizon=1.0, D_footprint=iso_complete, D_stage=ia_date,
D_basis=cap, D_tech=Solar+Battery, D_ie_exit=LOOSE_EXIT, to 11.1750, at
D_horizon=5.0, D_footprint=iso_complete, D_stage=q_date, D_basis=cap,
D_tech=Wind, D_ie_exit=STRICT_EXIT. A one-at-a-time star through the published
cut touches 15 of the 576 cells, 2.60 per cent of the space, and spans 0.0401
to 4.9902. Both true extremes lie outside it, the minimum by 0.0401 and the
maximum by 6.1848, and the published reading of 1.6626 sits 9.5124 below the
true maximum.

## Finding 5 - the British exit rate is reported with an untested confound

A5 asked whether the British exit rate depends on which snapshot is used as the
entry gate. It is inadmissible. Its claim-true control, a synthetic panel in
which exit is independent of entry snapshot by construction at a probability of
0.086, returned a cohort range of 0.0356 against a registered SURVIVES band
capping the range at 0.03. The band sits inside the noise floor of its own
statistic: the binomial standard error of a 0.086 rate is 0.0249 at the
control's smallest cohort, and the statistic is the range of six such
estimates. The attack cannot separate a real dependence from sampling
variation, and repairing it needs a new falsification condition, which is an
adversary decision and not an analyst one. Amendment 1's licensing control did
fire, returning a range of 0.2109 against a designed spread of 0.18, so the
statistic is not inert; it is the claim-true side that fails.

C5 is therefore reported as an untested confound. The British exit rate is
printed in the atlas below with that label attached, and no stability claim is
made for it anywhere.

---

## The atlas

All rates are cohort exit shares. No row carries a verdict word and no row is a
bound on anything. The five columns are five registers observed at five points
of the connection journey, and two of the three cross-jurisdiction orderings are
forced by nesting rather than measured.

| register and cut | exit share | basis | n |
|---|---:|---|---:|
| United States, lifetime status, 2000 to 2020 cohort | 0.7087 | count | 22,279 |
| United States, lifetime status, 2000 to 2020 cohort | 0.7519 | capacity | 3,577.4 GW |
| United States, from request, h = 3.1 y, date-complete footprint | 0.5035 | count | 11,079 |
| United States, from request, h = 3.1 y, all regions | 0.3300 | count | 22,279 |
| United States, from request, h = 3.1 y, date-complete footprint | 0.5488 | capacity | 1,664.0 GW |
| United States, from signed agreement, h = 3.1 y, date-complete footprint | 0.3563 | count | 2,416 |
| United States, from signed agreement, h = 3.1 y, all regions | 0.2529 | count | 3,934 |
| Ireland, ECP-2.2 transmission leg, h = 3.1 y, loose exit | 0.2143 | count | 28 |
| Ireland, ECP-2.2 transmission leg, h = 3.1 y, strict exit | 0.0714 | count | 28 |
| Ireland, ECP-2.2 transmission leg, h = 3.1 y, loose exit | 0.2170 | capacity | 2,226.3 MW |
| Great Britain, first seen December 2023, h = 2.6 y, disappearance | 0.0864 | count | 486 |

Every United States row measured from the signed agreement inherits Finding 1.
The Irish rows rest on one batch cohort of 28 projects: the loose exit share
carries a Wilson interval of 0.1021 to 0.3954 and the strict share one of
0.0198 to 0.2265, and those two intervals overlap across almost their whole
length, so the pair of point estimates is not a definitional finding. The
British row is a disappearance measure on a register with no exit status, and it
carries the untested confound of Finding 5; its Wilson interval is 0.0646 to
0.1148.

### The Irish cell in full

The ECP-2.2 (2021 batch) transmission Category A leg, restated in the October
2024 publication with a per-project status column, has 28 projects: Contracted
19, Energised 1, Live 2, Removed 2, Lapsed 4. Connection, that is Energised, is
0.0357 with a Wilson interval of 0.0063 to 0.1771. The application window closed
at the end of September 2021 under CRU/20/060, so October 2024 is a queue age of
about 3.1 years.

Full-batch attrition cannot be pinned from the open publications. The initial
Category A list is 85 projects, 84 of which the word-position extractor parses,
at 2,880.4 MW parsed against 2,897 MW stated. It splits into this 28-project
transmission leg and a larger distribution leg whose per-project statuses were
not resolved. The 28 November 2025 contracted reports give progression rather
than attrition, because attrited projects are simply absent from them: 21 of the
84 initial-list projects reach the contracted list, a progression lower bound of
0.25, out of 128 contracted generators in total.

### The British cell in full

On the UK-22 TEC snapshot panel, seven snapshots from 14 February 2023 to 17
July 2026, consumed and not rebuilt, the cleanest entry cohort is the 486
projects first seen on 8 December 2023: 42 exited without reaching Built and 12
reached Built, 0.0247 with a Wilson interval of 0.0142 to 0.0427, and 432 remain
queued. The existing-stock cohort at the first snapshot, 953 projects at mixed
queue ages up to 3.42 years, shows 0.0567 exited and 0.3757 already Built and is
context only, not an entry cohort.

### United States technology detail

Exit at h = 3.1 years measured from the signed agreement, by technology, each
inheriting Finding 1: Solar 0.1209 on 1,096 rows, Wind 0.4224 on 1,439, Gas
0.2480 on 392, Solar plus Battery 0.0246 on 237, Battery 0.0437 on 157. The
committed cohort's technology mix is Wind 0.370, Solar 0.341, Gas 0.105, Other
0.057, Battery 0.040, Hydro 0.031, Coal 0.029 and Diesel 0.008. These are
reported as description. The register dropped the claim that technology mix
moves the cross-jurisdiction contrast, because the technology that moves it was
chosen after inspecting which technology the Irish batch is heavy in.

### Withdrawal-date coverage by region

The share of withdrawn rows carrying a withdrawal date: ISO-NE 0.988, PJM
0.983, CAISO 0.982, MISO 0.938, SPP 0.726, ERCOT 0.487, NYISO 0.487, Southeast
0.350, West 0.121. This is why the timed figures are quoted on the four-region
footprint, and Finding 2 is the test that the restriction is not itself a
selection on the outcome.

## The two released artefacts

`data/processed/attrition_crosswalk.csv` records, for each of the three
registers, the entry event, the entry stage, the loose and strict exit events,
the connection event and the committed-stage proxy. Its decisive row is
certified by Finding 3.

`data/processed/institutional_coding_table.csv` records five queue designs on
five dimensions with primary-source citations: the pre-reform British
first-come-first-served register against British Gate 2, the United States
serial baseline under Order No. 2003 against first-ready clusters under Order
No. 2023, and Ireland's annual capped ECP-2 batches. The coding is documentary
and no statistic in this paper is estimated from it.

---

## Provenance, caveats and known limits

- Data. United States: the LBNL complete interconnection-request file through
  2025, an open download with no registration, 38,201 request rows. Ireland:
  nine EirGrid publications from cms.eirgrid.ie. Great Britain: the UK-22 TEC
  snapshot panel, owned by the same programme, consumed with its documented
  semantics and cited rather than re-derived. Bytes, sha256 and URLs in
  `data/raw/MANIFEST.md`, about 17.8 MB stored. No account, wall or challenge
  was bypassed anywhere.
- The agreement-date recording failure of Finding 1 is the paper's principal
  limitation and its principal finding at once. It is stated at the point each
  affected number is given.
- The Irish arm is one batch cohort of 28. Its interval dominates every
  cross-jurisdiction quotient anyone might form, which is part of why no such
  quotient is claimed.
- The British arm is a disappearance measure on a panel that starts in February
  2023, and whether it depends on the entry snapshot is untested.
- Whether a United States signed agreement, an Irish batch connection offer and
  a British transmission-entry agreement are the same commitment stage cannot be
  established from open data. The crosswalk labels the alignment as an
  alignment wherever it is used.
- Whether queue design affects attrition at all is not answerable in these data.
  There is no within-register design variation with a control group. This was
  the project's motivating question and the honest answer is that it is out of
  reach here.
- Determinism. SEED=0 throughout. The rewritten `05_headline_attacks.py`
  reproduces A1's registered-flag figures of 0.8234, 0.7881 and 0.3386 and its
  missing-date share of 0.5691 independently, from the parquet panel rather
  than from A1's output.

## What the abstract can carry

Three connection-queue registers, in the United States, Ireland and Great
Britain, are not comparable as delivered, and this paper measures why rather
than comparing them anyway. The United States register does not record the
interconnection-agreement date on 56.91 per cent of the rows whose commitment
status is known with certainty, so no statistic conditioned on that field
survives correction: the share of the 2000 to 2020 cohort with no recorded
agreement moves from 0.8234 to 0.2959 when the failure is corrected within
region. Great Britain's register carries no exit status at all, on 0 of 11,801
project-snapshot rows across 10 string columns, so British attrition can only be
a disappearance measure. Ireland's one cohort with recoverable transitions has
28 projects. The cross-register attrition ratio that a comparison would rest on
runs from 0.0000 to 11.1750 across the pipeline's own 576 admissible
specifications, so it is a property of the cut and not of the designs. What the
paper contributes is the atlas, a definitional crosswalk certified true of the
three registers as delivered, an institutional coding table, and a recording
diagnostic that any future comparison will have to clear first.
