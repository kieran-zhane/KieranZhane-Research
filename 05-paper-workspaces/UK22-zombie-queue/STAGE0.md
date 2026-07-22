# UK-22 (E2) The Zombie Queue - Stage-0 identification report

Verdict: PASS. Run 2026-07-21 by code/00_stage0.py (SEED=0) against the real
downloaded data. Numbers below are printed by that script and stored in
results/stage0.json. A PASS means the design exists in the files on disk: the
three legs of the paper (planning survival, transmission-queue attrition, and
the developer-credit margin) are each observable in usable quantity.

## What the design needs, and whether the data supplies it

The paper measures three things. Stage-0 confirms each is observable before any
build.

1. Planning survival and duration (REPD): can attrition and progression be
   counted, and can durations be built from status-transition dates?
2. Transmission-queue attrition (TEC): can snapshot diffing recover queue exits,
   and is the Gate 1/Gate 2 classification present?
3. The developer-credit margin (Companies House): can queue developers be joined
   to filed accounts at a usable rate, and is the balance-sheet substance
   taxonomy plus an insolvency signal observable?

## Check (i) - REPD planning survival: PASS

- Three usable vintages on disk: September 2021 (6,688 rows), Q3 2025 (13,524),
  Q1 2026 (14,316). Each carries Development Status (short) and all six of the
  transition-date columns tested (Planning Application Submitted, Planning
  Permission Granted, Under Construction, Operational, Planning Permission
  Refused, Planning Application Withdrawn).
- Latest vintage: 2,665 rows in attrition states (Application Refused/Withdrawn,
  Abandoned, Planning Permission Expired, Appeal Refused/Withdrawn,
  Decommissioned), 9,134 in progression states (Awaiting/Under Construction,
  Operational), 2,517 pending. Both the events and the survivors exist in
  quantity.
- Durations are computable from the embedded transition dates. Illustrative
  application-to-operational time: n=2,916, median 2.04 years, p90 6.58 years.
- Schema consistency: the header "Planning Permission  Granted" carries a double
  space in the 2025/2026 vintages and a single space in September 2021 (whitespace
  normalised in code); the September 2021 identifier column is "Ref" rather than
  "Ref ID". Both are trivial, documented reconciliations, not obstacles.

## Check (ii) - TEC transmission-queue attrition: PASS

- Seven snapshots on disk spanning 2023-02-14 to 2026-07-17, growing from 953 to
  2,070 unique projects: a genuine multi-vintage queue panel.
- Project identifiers are Salesforce record IDs, 15-character in the 2023
  snapshots and 18-character (15 plus a 3-character checksum) from 2024 on;
  truncating to 15 characters reconciles the format change. On the reconciled
  key the full-span diff shows 892 projects persisting, 61 exits and 1,178
  entries; summed over the six consecutive intervals there are 129 queue-exit
  events. Snapshot diffing therefore recovers real exits (the core RQ1 signal).
  Project Number (PRO-00xxxx) is present from 2024 as an alternate key.
- The Gate column is present in the current register and populated: 725 projects
  at Gate 1, 60 at Gate 2, 1,431 unclassified. The post-November-2025 reform
  classification (RQ1/RQ2) is observable.
- TEC-to-REPD join keys are workable but imperfect on exact-normalised match:
  developer name (TEC Customer Name in REPD Operator) 23.8 per cent, project name
  (TEC Project Name in REPD Site Name) 7.8 per cent. These are exact-match lower
  bounds; the two registers are complementary rather than a clean one-to-one
  join (TEC is transmission-connected projects, REPD is planning-tracked
  projects), so the paper treats them as two survival panels with a partial
  developer-name bridge, not a merged spine. This is a scoping note for G1, not a
  blocker: each leg stands on its own register.

## Check (iii) - the developer-credit margin (Companies House): PASS

This is the moat leg and it is the strongest result.

- The shared Companies House register holds 5,734,779 companies (5,728,499
  unique normalised names).
- Of 1,386 unique queue developers, 1,336 match a Companies House company on an
  exact-normalised name join: a 96.4 per cent match rate.
- The named 100-entry seeded sample (SEED=0) matches at 97.0 per cent (97/100).
  Both numbers use a deliberately conservative exact-normalised join; the UK-1a
  fuzzy and address-assisted discipline would recover more of the residual.
- The balance-sheet substance taxonomy is observable and well spread across
  matched developers: 354 FULL, 266 TOTAL EXEMPTION FULL, 264 SMALL, 161 AUDIT
  EXEMPTION SUBSIDIARY, 110 MICRO ENTITY, 106 DORMANT, 46 NO ACCOUNTS FILED,
  among others. 262 of 1,336 matched developers (19.6 per cent) file thin
  accounts (micro, dormant, none, or total-exemption-small): the "zombie"
  substance question (RQ2) is answerable.
- Insolvency margin: 6 matched developers already carry an insolvency or
  strike-off Companies House status. The on-disk gazette_events_linked parquet
  is a partial sample feed (55,716 rows) and returns zero direct hits for this
  developer set, as expected of a sample; the full Gazette pull uses the shared
  pipeline and is a G1 task. Company_status already supplies the insolvency
  signal for a Stage-0 read, so the margin is confirmed observable.

## Verdict

PASS. All three legs are observable in usable quantity on the data already on
disk. The verdict-carrying numbers are the 96.4 per cent developer-to-Companies
House match rate (the moat), the 2,665 attrition-state and 9,134 progression-state
REPD rows with computable durations (median 2.04 years application-to-operational),
and the reconciled TEC diff (892 persisted, 61 exits, 1,178 entries; 725 Gate-1 /
60 Gate-2). No user-side unblock is required for the core design.

## Honest limitations carried into G1 (not Stage-0 blockers)

- Only three REPD vintages are on disk; the design's status-history durations
  come from the embedded transition-date columns within each vintage (a single
  recent vintage already yields durations), and additional quarterly vintages
  strengthen left-censoring handling and cross-checking. More vintages are open
  downloads to be stacked at G1.
- The TEC snapshot series begins in February 2023; queue history before then is
  recoverable only from further Wayback captures (SPEC Stage-0 plan). The queue
  as it existed pre-2023 is a known coverage gap, to be stated in the paper.
- The TEC-to-REPD exact-name bridge is partial (23.8 per cent developer, 7.8 per
  cent project); the two registers are treated as separate survival panels, and
  any cross-register statistic is reported with its match rate stated.
- The Gazette insolvency dating requires the full shared Gazette pull at G1; the
  Stage-0 insolvency read relies on Companies House company_status only.
