# UK-42 RESULTS - connection-queue attrition under three queue designs (G1+G2)

All numbers below are computed by the pipeline in `code/` on real downloaded
data (provenance in `data/raw/MANIFEST.md`). Nothing is estimated, assumed or
carried over from Stage 0 without recomputation. Run 2026-07-24, SEED=0,
deterministic; a second end-to-end run reproduced all seven results JSON
byte-identically (checksummed). No randomness enters any headline: every figure
is a full count or an Aalen-Johansen cumulative incidence.

Scripts, run in order: `01_us_panel.py` (LBNL request-level panel; lifetime,
all-request and committed cohort attrition), `02_ie_panel.py` (EirGrid ECP-2.2
batch statuses and contracted-list linkage), `03_gb_panel.py` (UK-22 TEC
snapshot panel consumed, GB cohort attrition), `04_coding_crosswalk.py`
(institutional coding table and definitional crosswalk with verified
citations), `05_headline_attacks.py` (the named statistic and the two
pre-specified attacks). Shared estimation helpers in `code/g2_common.py`.
Machine-readable outputs: `results/us_panel.json`, `results/ie_panel.json`,
`results/gb_panel.json`, `results/coding_crosswalk.json`,
`results/headline.json`, `results/attack.json`, `results/support.json`; the
full printed run in `results/g2_run.log`; processed tables and the two released
artefacts under `data/processed/`.

Scope carried from Stage 0 and binding on the abstract: this is a measurement
paper. Queue design is endogenous to system stress and to what each register
admits, so every statement is associational, ordering and timing, no causal
claim. Headline comparisons are made only within matched observation horizons
(h at most about 4 to 5 years, set by the young GB snapshot panel and the Irish
ECP-2 batches); the deep US history is reported as context, never compared at
unmatched horizons. The Irish arm rests on the one batch cohort with explicit
per-project statuses (the ECP-2.2 transmission leg, n=28) and every Irish rate
carries a Wilson interval.

---

## The statistic named before the attack

Fixed in `code/05_headline_attacks.py` before any attack was run: the
cross-design queue-attrition ratio, the compression of the three-design
attrition gradient to the United States over Ireland attrition ratio, which is
what a "queue design drives attrition" headline rests on.

Naive, horizon-unmatched, the strongest number the design produces: the United
States withdraws 75.2 per cent of the capacity (70.9 per cent of the projects)
that entered its interconnection queues in 2000-2020 (22,279 Generation
requests, 3,577 GW; reproducing the Queued Up 2026 headline of 13 per cent
operational, 75 per cent withdrawn, 10 per cent active to a maximum 0.7 pp),
against Ireland's 21.4 per cent removed or lapsed at queue age about 3.1 years
and Britain's 8.6 per cent exited at about 2.9 years. That is a 3.3 times
(count) to 3.5 times (capacity) apparent design gap.

The two attacks were pre-specified with it: (1) cohort-horizon matching, the
three queues have different age structures and the US number is a lifetime rate
against Ireland's 3-year rate; (2) definitional and entry-stage harmonisation,
the three registers observe different commitment stages and define exit
differently.

## Finding 1 (headline) - the two attacks overturn the design gradient

The naive 3.3 times gap collapses to about parity once horizon and register
stage are matched. Attrition, exit without connection, at matched queue age
about 3.1 years, project-count basis unless stated:

| cut (US measure) | US | Ireland | US/IE | outcome |
|---|---:|---:|---:|---|
| naive: US lifetime withdrawn vs IE h3.1 | 0.709 | 0.214 | 3.31 | starting point |
| naive on capacity | 0.752 | 0.217 | 3.51 | starting point |
| attack 1: US all-request at h3.1 (ISO-complete) | 0.503 | 0.214 | 2.35 | WEAKENED |
| attack 1: US all-request at h3.1 (all regions) | 0.330 | 0.214 | 1.54 | WEAKENED |
| attack 2: US committed (from signed IA) at h3.1 (ISO) | 0.356 | 0.214 | 1.66 | OVERTURNED |
| attack 2: US committed at h3.1 (all regions) | 0.253 | 0.214 | 1.18 | OVERTURNED |
| attack 2: US committed solar at h3.1 (tech-matched) | 0.121 | 0.214 | 0.56 | OVERTURNED |

Attack outcome: OVERTURNED. Matching the observation horizon alone cuts the US
number from 70.9 per cent (lifetime count) to 50.3 per cent (h about 3.1 years,
on the ISO footprint where withdrawal dates are complete) and the ratio from
3.3 to 2.35, so a third of the apparent gap was pure horizon (attack 1,
weakened). Matching the register stage as well, US withdrawal measured forward
from the signed interconnection agreement, the stage comparable to Ireland's
post-offer and Britain's post-agreement registers, cuts the US number to 25 to
36 per cent and the ratio to 1.2 to 1.7 times; matching technology in addition
(US committed solar 12.1 per cent against Ireland's solar-heavy batch 21.4 per
cent) reverses it to 0.56 times. The apparent 3.3 times design gap is an
artifact of the three registers observing different entry stages and defining
exit differently, not a property of queue design.

The standing least-favourable-cut rule, applied to the overturn: the cut that
most preserves a gap is the ISO-complete, all-technology, stage-matched cell,
1.66 times, and even there the naive gap is more than halved. Ireland's n=28
Wilson interval on 21.4 per cent is [10.2, 39.5] per cent, so no matched cut is
statistically distinguishable from parity (US/IE spans below and above 1 across
the defensible cuts). The abstract's number is therefore the matched-horizon,
matched-stage ratio of about 1.2 times (0.6 times tech-matched, 1.7 times least
favourable), down from a naive 3.3 times: the cross-design attrition gradient is
a commitment-stage artifact, not a design effect.

## Attack 1 - cohort-horizon matching

The confound: the US record runs to 20 years and Ireland's and Britain's to
about 3, so the naive contrast compares a US lifetime rate to a 3-year rate.
Recomputed as the Aalen-Johansen competing-risks cumulative incidence of
withdrawal from the interconnection-request date, read off at Ireland's horizon
h about 3.1 years, on the 2000-2020 Generation cohort (every member of which is
observed at least 5 years, so there is no censoring before h and the estimator
is exact):

- US all-request at h3.1: 50.3 per cent [Wilson 49.4, 51.3] on the
  ISO-complete footprint (CAISO, PJM, ISO-NE, MISO, where 94 to 99 per cent of
  withdrawals carry a date), 54.9 per cent on capacity; 33.0 per cent across
  all regions on the Aalen-Johansen
  estimator that treats undated exits as censored. The all-regions number is a
  lower bound because the non-ISO West (12 per cent of withdrawals dated),
  Southeast (35 per cent) and ERCOT and NYISO (49 per cent) under-report
  withdrawal dates; the ISO-complete cell is the clean anchor and is quoted as
  the primary US horizon-matched number.
- US/IE falls from 3.3 to 2.35 (ISO-complete) or 1.54 (all-regions lower bound).

Outcome: WEAKENED. The ordering survives horizon matching, but a third of the
apparent gap was the horizon.

## Attack 2 - definitional and entry-stage crosswalk

The confound, and the heart of the paper: the three registers capture different
commitment stages, and "exit without connection" means different things in each
(`data/processed/attrition_crosswalk.csv`). The US LBNL record is the
interconnection request, the earliest, cheapest, most speculative point of
entry; a US withdrawal is any withdrawal from that queue. Ireland's ECP-2 batch
list is planning-permission-filtered at entry and its exit is an explicit
Removed or Lapsed status. Britain's TEC register is the transmission-entry
agreement, the most committed stage, and it carries no explicit withdrawal
status at all, so British attrition can only be a disappearance measure. A raw
attrition contrast conflates queue design with the stage each register observes.

Matched on commitment stage, US withdrawal measured forward from the signed
interconnection agreement (`ia_date`), the stage comparable to Ireland's
post-offer statuses:

- US committed at h3.1: 35.6 per cent (ISO-complete), 25.3 per cent (all
  regions); the ratio to Ireland falls to 1.66 or 1.18.
- The register semantics land almost on top of each other: the US 2000-2020
  cohort's committed lifetime withdrawal is 21.1 per cent, against Ireland's
  21.4 per cent removed or lapsed. Once you condition on reaching commitment,
  the least-gated US queue and the batch-gated Irish queue shed the same share.
- Matched on technology as well (Ireland's ECP-2.2 batch is about 72 per cent
  solar, the US committed cohort 37 per cent wind and 34 per cent solar): US
  committed solar attrition at h3.1 is 12.1 per cent [Wilson 9.5, 13.2],
  against Ireland's 21.4 per cent; the ratio reverses to 0.56 times.
- The strictest common definition is unavailable for a clean three-way cut:
  Britain has no explicit exit status, and Ireland's strict Removed-only cut is
  7.1 per cent [Wilson 2.0, 22.7] against its loose Removed-plus-Lapsed 21.4 per
  cent, a definitional swing as large as the whole cross-design gap.

Outcome: OVERTURNED. Under stage and technology matching the design gap
disappears or reverses; the strict-versus-loose definitional swing inside a
single register is as large as the naive cross-design gap.

## Finding 2 - the gradient is a commitment-stage gradient

Attrition at h about 3.1 years falls monotonically as the register's commitment
stage rises, which is the mechanism behind Finding 1:

| register stage | jurisdiction | attrition at h ~ 3y |
|---|---|---:|
| interconnection request (least filtered) | US (ISO-complete) | 0.503 |
| signed interconnection agreement | US (ISO-complete / all) | 0.356 / 0.253 |
| batch connection offer | Ireland | 0.214 [0.102, 0.395] |
| transmission-entry agreement (most committed) | GB | 0.086 [0.065, 0.115] |

The cross-design ordering US then Ireland then GB is exactly the ordering of
how committed the population each register admits already is. Read as designs it
looks like batch-gating and reform suppress attrition; read as stages it is one
curve.

## Finding 3 - the US lifetime rate is a pre-commitment rate

Decomposing the 2000-2020 cohort by whether a project ever reached commitment
(`results/support.json`): 71.6 per cent of the cohort never signs an
interconnection agreement; among those, 90.6 per cent withdraw; among the 28.4
per cent that do commit, only 21.1 per cent withdraw. The headline 71 per cent
lifetime withdrawal is dominated by pre-commitment speculative requests, which
the Irish batch list and the British TEC register never admit in the first
place. This is why the naive cross-design comparison is not like for like: it
compares a queue measured from speculative entry to two queues measured from a
filtered, committed stage.

## Finding 4 - technology composition moves the cross-design contrast on its own

US committed attrition at h3.1 by technology
(`results/support.json`): solar 12.1 per cent [9.5, 13.2], Solar-plus-Battery
2.5 per cent, battery 4.4 per cent [1.8, 8.1], gas 24.8 per cent [20.7, 29.3],
wind 42.2 per cent [39.7, 44.8]. The US 2000-2020 committed cohort is wind-heavy
(37 per cent) and Ireland's ECP-2.2 batch is solar-heavy, so a like-technology
comparison (solar to solar) puts the US below Ireland. Technology mix alone can
flip the sign of the cross-design contrast, which is why the paper reports
within-technology results and refuses a pooled design headline.

## Finding 5 - the Irish cell, its capacity basis and the full-batch bound

The ECP-2.2 (2021 batch) transmission Category A leg, restated in the October
2024 TSO publication with an explicit per-project Status column, is the one
Irish cohort with recoverable transitions: Contracted 19, Energised 1, Live 2,
Removed 2, Lapsed 4, of 28. Loose attrition (Removed plus Lapsed) is 21.4 per
cent [Wilson 10.2, 39.5], 21.7 per cent on MEC capacity (of 2,226 MW);
connection (Energised) is 3.6 per cent [0.6, 17.7]; the rest is censored
(contracted or live, still in process). The window closed end-September 2021
(CRU/20/060), so October 2024 is queue age about 3.1 years.

Full-batch attrition cannot be pinned from the open publications: the initial
Category A list is 85 projects (84 parsed by the word-position extractor), it
splits into this 28-project transmission leg and a larger distribution leg whose
per-project statuses were not resolved this gate, and the 28-November-2025 TSO
contracted lists give progression, not attrition, because attrited projects are
simply absent from them. The improved name linkage puts 21 of the 84
initial-list projects on the 2025 contracted list (a firm lower bound of 25 per
cent progression to a signed agreement); the clean batch attrition rate stays
the 21.4 per cent transmission-leg cell, reported with its interval and its
n=28.

## Finding 6 - the British cell is a disappearance measure at a committed stage

On the UK-22 TEC snapshot panel (7 snapshots 2023-02-14 to 2026-07-17, consumed
not rebuilt), the cleanest GB entry cohort is the 486 projects first seen in the
2023-12-08 snapshot, observed to the final snapshot at queue age about 2.9
years: 8.6 per cent [Wilson 6.5, 11.5] exited without reaching Built, 2.5 per
cent [1.4, 4.3] Built, the rest still queued. The existing-stock cohort at the
first snapshot (953 projects, mixed queue ages up to 3.4 years) shows 5.7 per
cent exited and 37.6 per cent already Built, and is context only, not a clean
entry cohort. Britain's low attrition is not evidence of a superior reformed
design: the TEC register carries no explicit withdrawal status, so GB attrition
is a disappearance measure (looser than the US and Irish explicit flags), and
the register sits at the most committed stage, so the population is the most
filtered of the three. Britain's number is the extreme case of the
commitment-stage gradient, not a fourth design result.

## Institutional coding table (verified citations)

`data/processed/institutional_coding_table.csv`, five designs on five
dimensions, citations checked against the primary regulators 2026-07-24: GB
pre-reform first-come-first-served TEC queue (CUSC, NESO register guidance)
against GB Gate 2 (Ofgem TMO4-plus package approved 15 April 2025, Gate 2
Criteria Methodology Final Decision April 2025, CUSC CMP434/435); US serial
Order No. 2003 baseline against US Order No. 2023 first-ready clusters (FERC
Order No. 2023, RM22-14-000, issued 28 July 2023; Order No. 2023-A issued 21
March 2024); Ireland's annual capped ECP-2 batches (CRU/20/060 ECP-2 Decision,
10 June 2020, batch windows September 2020 to 2022). Full reference verification
and the mandatory exhaustive nearest-neighbour re-scan are the G3 obligations.

---

## Provenance, caveats and known limits

- Data. US: LBNL complete interconnection-request file thru 2025 (open
  download, no registration; 38,201 request rows; codebook on sheet 04). IE:
  nine EirGrid publications from cms.eirgrid.ie (ECP-2.2, 2.3, 2.5 batch
  results and the two 28-November-2025 TSO contracted reports; open downloads).
  GB: the UK-22 TEC snapshot panel, owned, consumed with its documented
  semantics. Bytes, sha256 and URLs in `data/raw/MANIFEST.md`; total stored
  about 17.8 MB. No account, no wall and no challenge was bypassed anywhere.
- The US withdrawal-date coverage is region-dependent (98 to 99 per cent in
  CAISO, PJM, ISO-NE, 94 per cent MISO, but 12 per cent in the non-ISO West, 35
  per cent Southeast, 49 per cent ERCOT and NYISO). Every timed US figure is
  quoted on the ISO-complete footprint as primary, with the all-regions
  Aalen-Johansen lower bound alongside; lifetime status shares use all regions
  (status, not date, is complete). This is a data limitation, documented, not
  worked around.
- The Irish arm is one batch cohort of 28 projects with explicit statuses; the
  21.4 per cent point carries a wide Wilson interval [10.2, 39.5] and dominates
  every cross-design ratio's uncertainty. The distribution leg (the majority of
  Category A projects by count) and the remaining batch publications (ECP-2.1,
  2.4, GSS) are enumerated but not resolved to per-project status this gate;
  they are the first G1 extension and would tighten the Irish cell.
- The British attrition is a disappearance measure (the TEC register has no
  withdrawal status), on a panel that starts 2023-02, so GB claims stay
  horizon-limited and GB is not entered into any strict-definition comparison.
  A one-snapshot gap that later reappears is not counted as an exit (last-seen
  must be a non-final snapshot), but register-update timing near the final
  snapshot is a residual channel and is flagged.
- The commitment-stage match uses the signed interconnection agreement as the
  US analogue of the Irish offer and the British agreement; `ia_date` is present
  for a subset of committed US requests, and the committed cohort's lifetime
  withdrawal (21.1 per cent) and its from-IA cumulative incidence (25 to 36 per
  cent at h3.1) bracket the stage-matched US rate. The match is a
  stage-alignment, not an identical legal instrument across jurisdictions, and
  is stated as such.
- Framing. Queue design is endogenous to system stress and to register scope;
  every statement is measurement and ordering, no causal claim is load-bearing.
  Capacity and count bases are both reported; the count basis is primary for
  the cross-design comparison because capacity is dominated by a few very large
  offshore and gas requests whose mix differs across jurisdictions.
- Determinism. SEED=0 throughout; no resampling anywhere; a full re-run
  reproduced all seven results JSON byte-identically (checksummed). Printed
  output in `results/g2_run.log`.

## What the abstract can carry

Across three connection-queue designs the apparent gulf in attrition, the
United States withdrawing three quarters of requested capacity where Ireland's
batch-gated queue loses a fifth and Britain's reformed queue under a tenth, is
almost entirely an artifact of the registers observing different points in the
connection journey. Matched on observation horizon the US-over-Ireland
attrition ratio falls from 3.3 to 2.35 (weakened); matched on commitment stage
as well it falls to about 1.2 times (0.6 times when technology is matched, 1.7
times at the least favourable cut), and the US committed queue and the Irish
batch queue shed the same fifth of their projects (21.1 against 21.4 per cent).
Most of the headline US attrition is pre-commitment speculative withdrawal that
the Irish and British registers never admit. The honest headline is the
pre-registered alternative: queue design is not shown to drive attrition mass;
what drives the cross-design contrast is the entry stage each register captures,
the technology mix, and the definition of exit, and the released artefacts, the
institutional coding table and the definitional crosswalk, are what let the next
study compare like with like.
