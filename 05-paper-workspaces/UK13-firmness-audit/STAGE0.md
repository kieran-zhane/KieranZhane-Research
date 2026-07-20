# UK-13 (candidate E1) Stage-0 identification checks — run 2026-07-20

Verdict: MARGINAL. The design exists in the data at usable coverage, with one leg
thin: the metered-output archive starts 2019-02-01, so the first two delivery years
carry a declared-availability-only measure unless a user-side unblock is taken.
Full machine-readable record: results/stage0.json. Script: code/00_stage0.py
(real downloads and live open API calls only; every number below was printed
by the run).

## Check (i): register BMU identifiers at usable coverage pre-2020 — PASS
The component register's capacity columns are blank before delivery year 2023
(measured on the file), so the obligation unit is the CMU, weighted by Auction
Acquired Capacity Obligation from the CMU register, which is populated for every
delivery year. A CMU counts as matched if any of its components' Component IDs
exactly matches an Elexon or National Grid BMU id in the Elexon registry
(3,035 BMUs).

Capacity-weighted match rates of awarded obligation MW:

| Delivery year | Awarded CMUs | Obligation MW | BMU-matched MW | Weighted match |
|---|---|---|---|---|
| 2016 (TR only) | 57 | 803 | 0 | 0.0% |
| 2017 | 446 | 54,733 | 44,228 | 80.8% |
| 2018 | 525 | 55,039 | 43,481 | 79.0% |
| 2019 | 438 | 49,970 | 41,918 | 83.9% |
| 2020 | 516 | 53,382 | 44,000 | 82.4% |
| 2024 | 768 | 48,402 | 38,407 | 79.3% |
| 2029 | 691 | 40,109 | 30,644 | 76.4% |

Pooled pre-2020 delivery years: 160,545 MW obligation, 129,627 MW in BMU-matched
CMUs, 80.7% capacity-weighted (threshold 50%). The unmatched fifth is DSR and
non-BM distribution capacity, which becomes a stated scope boundary of the audit
(the delivery year 2016 transitional auctions are wholly DSR/small-scale and are
excluded for exactly that reason). The 2023-2029 register rows include very large
domestic-flexibility component populations (1.85m register rows in total); the
CMU-level join is unaffected.

The RQ2 comparator exists: the de-rating factor vector loads with 801 auction x
technology-class rows across all 25 auctions, including 367 storage-class rows.
It contains no interconnector rows; interconnector factors are published in DESNZ
auction-guidelines documents (public) and are a G1 fetch item.

## Check (ii): CMN archive depth, or commit to the LoLP-margin definition — PASS
- LOLPDRM archive floor: empty on 2016-03-15, populated from 2016-09-15
  (1,596 rows that publish day); 2017-01-15 returns 1,548 rows. The archive covers
  every CM delivery year. Constraint: publish-time windows of at most 12 hours per
  call, which sets the G1 harvest design (2 calls per day, about 7,200 calls for the
  full window, or windowed harvesting around candidate tight days).
- Tight-day retrievability (minimum de-rated margin in the sampled publish
  windows): 2020-11-04 min DRM -1,800.5 MW with 16 sub-500 MW records;
  2025-01-08 min DRM 424.7 MW with 2 sub-500 MW records; 2017-01-26 min
  4,361.1 MW; 2019-01-24 min 3,247.0 MW. Stress ordering matches the known
  record (the 2020-11-04 and 2025-01-08 margin events).
- CMN archive depth: NOT confirmed for the full window. The SYSWARN endpoint
  carries CAPACITY MARKET NOTICE publications only from 2024 (4 in 2024, 3 in
  2025, zero before), and ELECTRICITY MARGIN NOTICE only from 2025 at this
  endpoint. Committed accordingly (the candidate section pre-authorises this):
  the primary stress-hour definition is the de-rated-margin percentile from the
  LOLPDRM archive; the CMN-equivalent trigger (4-hour-ahead DRM below 500 MW)
  is reconstructed from LOLPDRM and cross-checked against SYSWARN where it
  exists. Both definitions are ex ante and fully archival.

## Check (iii): B1610 backfill reaches 2017 — FAIL as stated, mitigated
- B1610 floor measured precisely: empty through 2019-01-31, populated from
  2019-02-01 (4,146 BMU records at SP36 that day). The Insights backfill does NOT
  reach 2017.
- Mitigation measured: MELS (declared maximum export limit, the availability
  declaration itself) is populated from 2016-10-15 (1,925 records in a single
  half-hour window), covering all delivery years. The method's availability
  metric is min(declared MEL, metered capability); the declared leg exists
  everywhere, the metered leg from 2019-02-01, covering delivery years 2019
  onwards, 7 of 9 completed delivery years.
- Join works on a real tight settlement period (2025-01-08 SP35): B1610 returned
  5,996 BMU records, MELS 4,447 records; 76.3% of delivery-year-2024 obligation
  MW sat in CMUs observed in MELS in that half hour, 79.1% in B1610.
- User-side unblock (optional): an Elexon Portal scripting key (free registration,
  user-side) unlocks S0142/P114 settlement metered volumes back to Oct 2017,
  restoring the metered leg for delivery years 2017 and 2018. Documented in
  data/raw/DATA-MANIFEST.md.

## Verdict: MARGINAL
The design exists in the data: the register-to-BMU crosswalk carries about 80% of
awarded obligation MW in every real delivery year including pre-2020; the
stress-hour set is definable ex ante from a fully archival margin series with a
reconstructible CMN trigger; availability is observable for CM units in real tight
periods at 76-79% of obligation MW. It is not a full PASS because the named
check (iii) fails as literally stated: metered output before 2019-02-01 is absent
from the open API, so delivery years 2017 and 2018 would be measured on declared
MEL alone (a weaker availability construct, vulnerable to stale declarations)
unless the Elexon Portal key unblock is taken. Proceed-to-G1 consequences:
headline window 2019-2026 with full min(MEL, metered) availability; 2017-2018
reported as a declared-availability annex unless the unblock lands; DSR and
non-BM capacity (about 20% of obligation MW) stated as a scope boundary with
class-conditional reporting.
