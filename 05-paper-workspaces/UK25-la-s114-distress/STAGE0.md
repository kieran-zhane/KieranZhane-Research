# UK25 (CR-5) -- Stage-0 identification gate

Run date: 2026-07-21 . Script: code/00_stage0.py . Machine output: results/stage0.json
Verdict: MARGINAL (the design exists in the data and every join resolves; it is thin on the rare terminal event and two secondary streams need completion at G1 and G2).

## What the gate tested

The design under test is a discrete-time hazard on the ordered municipal-distress event ladder (EFS application, then capitalisation direction, then s114 notice) for a panel of the principal English local authorities, 2010-11 to 2024-25, with covariates from MHCLG revenue-outturn accounts, triangulated against creditor-side PWLB lending and transaction-side council-tax collection. The gate runs six checks against the real files on disk.

## Results

C1 Covariate panel exists and spans the window.
15 MHCLG revenue-outturn vintages load, 2010-11 to 2024-25, every English authority. LA rows per vintage drift from 444 (2010-15) to 411 (2024-25), which reflects district-to-unitary reorganisations, not missing data. A stable authority identifier is present throughout: the E-code in every vintage, and the ONS code from 2014-15 onward. Principal-class authorities in a recent vintage (unitary, London borough, metropolitan district, county, shire district) number 317, consistent with the roughly 330 the candidate expected.

C2 Key financial fields are observable. In the recent vintage the header scan confirms unallocated reserves opening (1 April) and closing (31 March), earmarked reserves closing, net current expenditure, total service expenditure, external interest payments, and the council-tax requirement. RQ1's covariates (reserves depletion, debt-to-spending-power, debt service) are all present.

C3 Event ladder is observable and counted.
EFS: 87 authority-year events across the three per-year pages on disk (2024-25, 2025-26, 2026-27), 50 distinct authorities.
s114: 17 notices in the compilation, of which 11 are modern (2018 onward), across 13 distinct authorities (7 distinct in the modern wave).
The ladder is what makes the design workable: the terminal s114 event is genuinely rare, but EFS supplies dozens of authority-year events, and the two rungs are ordered stages of the same distress process.

C4 Join-key match rate (the crux structural check).
After a documented normaliser (suffix and abbreviation stripping) plus a seven-entry alias-and-reorganisation crosswalk, EFS matches 50 of 50 distinct authorities, s114 matches 13 of 13 distinct authorities (7 of 7 in the modern wave), and 267 of the 317 principal English authorities appear as named PWLB borrowers. The two names that needed the crosswalk are instructive rather than defective: "Nottingham" versus the accounts' "Nottingham City", and Northamptonshire, which was abolished in the April 2021 reorganisation and resolves to its predecessor body through the ONS code. Events land on panel units.

C5 Triangulation sources are observable and joinable.
PWLB creditor-side: the year-end stock file holds 16,076 loans for 1,456 borrowers, with advance dates spanning 1946 to 2026 (10,236 loans advanced 2010 or later) and columns for outstanding principal, loan rate, and maturity. This alone reconstructs each authority's drawdown history, maturity profile, and rate mix across the panel window, so RQ2 does not depend on a monthly-file backfill. The six monthly flow files (Jan to Jun 2026) confirm the monthly schema (counterparty name, amount advanced, interest rate, loan type, months to expenditure).
Council-tax transaction-side: the collection tables are ONS-keyed; three years are sampled on disk.

C6 Secondary-stream status.
The audit-delay record (RQ3) is not yet on disk.

## Verdict and reasoning: MARGINAL

The core design (RQ1 and RQ2) is fully observable on the real downloaded data. The covariate panel spans fifteen years with a stable join key and all the fields the hazard needs; the event ladder is present; every event and the creditor-side triangulation join to the panel; the transaction-side triangulation is ONS-keyed. This is not BLOCKED (no registration wall or user-side unblock is required for the core) and not FAIL (the design plainly exists in the data).

It is not a clean PASS for two honest reasons.

1. The terminal event is thin by nature. There are 11 modern s114 events and 50 distinct EFS authorities. The design anticipates this and mitigates it with the ordered ladder, out-of-time validation, and strictly class-conditional evaluation; the abstract-carrying claim will have to be a calibrated hazard with honest minimum-detectable-effect reporting, not a high-accuracy classifier. The thinness is a property of the phenomenon, so it caps the ambition rather than defeating it.

2. Two of the four research questions are not yet fully substantiated on disk. RQ3 (audit delay as a risk factor) needs the PSAA, NAO, and FRC backlog record, which is open but not yet downloaded. RQ2 is feasible now from the PWLB stock file, but a monthly-flow backfill would sharpen the drawdown-timing signal. Council-tax collection is present but only three years are sampled; the full annual series is a G1 pull.

## Named next actions before G2

- Download the local-audit backlog record (PSAA outstanding-opinions lists, NAO and FRC local-audit publications) into data/raw/audit/ and confirm it is authority-keyed. This unblocks RQ3.
- Pull the full council-tax collection-rate series (all years, all authorities) rather than the three sampled years.
- Replace the Wikipedia s114 compilation with a primary-source list (council records and Local Government Chronicle reporting), and extend the EFS event set backward to 2020-21 to 2023-24 from the collection page and historical releases, so the ladder has its full pre-2024 depth.
- Build the ONS or E-code predecessor-and-successor crosswalk for the reorganisations (Northamptonshire 2021; Cumbria, North Yorkshire, Somerset 2023, and others) so the panel is boundary-consistent through time.
- Reconstruct PWLB per-authority drawdown, maturity, and rate-mix histories from the stock advance dates; add monthly-flow backfill if a longer flow window is wanted.
