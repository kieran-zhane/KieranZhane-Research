# UK-21 (SUS-2) Stage-0 report — decommissioning provisions against operator solvency

Run 2026-07-21 by the gate agent. Script: code/00_stage0.py (deterministic, no network, open files only). Machine-readable results: results/stage0.json.

## Verdict: MARGINAL

The design exists and its hardest link is a clean pass, but two sides are thin on the data currently on disk. Neither thinness is a wall: both are open-data volume or infrastructure tasks, named below.

The make-or-break check (does the physical-liability register join to statutory accounts) is a 100 per cent pass, which is the result that most often kills a linkage paper. What is thin is the solvency panel depth and the RQ3 default-event outcome, for reasons that are structural and were partly anticipated in the SPEC.

## The five named checks against the real data

Check 1, liability-side existence: PASS. The NSTA field register loads with 478 fields. Status splits into 217 producing, 188 production ceased, 37 post-COP, plus 19 ceased-vent-consent, 7 and 1 suspended and 3 shelved, so 255 fields are ceased, post-COP or suspended, the decommissioning-active population. 456 of 478 fields carry a named current operator. 432 fields carry equity data and 393 of those sum to within 99 to 101 per cent (mean 99.53), so the licensee equity structure is present and internally consistent.

Check 2, physical-allocation units: PASS. 13,374 wellbores each carry a named responsible operator across 211 distinct operators, and there are 309 surface infrastructure points in place plus 11 removed across 30 reporting groups. Per-operator physical-unit counts are therefore constructible for a liability-share proxy.

Check 3, the join (make-or-break): PASS, strong. The NSTA licensed sub-area equity file embeds actual Companies House numbers in its operator, licensee and administrator organisation strings, for example "APACHE NORTH SEA LIMITED (04614761)" and "BRITOIL LIMITED (SC077750)". Extracting them yields 160 distinct UKCS entities (73 operators, 157 licensees, 75 administrators, with overlap), and all 160 of 160 match into the Companies House register snapshot, a 100 per cent match rate. This is a direct identifier join, not a fuzzy name match, so the linkage risk that the SPEC rated moderate is in practice low. (Note: the EQORG column carries equity percentages, not CH numbers; the numbers live in OPORG, LICORG and ADMORG. The earlier data manifest wording is corrected accordingly.)

Check 4, solvency-side observability: THIN, the binding constraint. The provisions concept is machine-readable: a live probe of a real UKCS operator filing (Anasuria Operating Company Limited, 09698591, in the March 2024 monthly product) reads core:ProvisionsForLiabilitiesBalanceSheetSubtotal directly from the iXBRL. But only 3 of 160 operators appear in the parsed accounts parquets on disk, and only 2 of 160 in the raw monthly zips, because the Companies House Accounts Monthly Data product contains only the accounts lodged in that one month and the workspace holds three months (September 2023, March 2024, May 2026). A full annual provisions panel therefore needs roughly twelve more monthly zips, which are open bulk downloads with no registration but run about 2 GB each, so they sit beyond the per-candidate cap and are an orchestrator or shared-infrastructure decision. Two further honest limits: the current shared iXBRL parser extracts balance-sheet totals only and must be extended to pull the provisions concept, and the FRC taxonomy has no decommissioning-specific structured tag, so the decommissioning provision is a bounded proxy (total provisions, defensible for pure-play UKCS operators, not for diversified majors) disclosed as such, exactly the section 3a identification-honesty stance the SPEC already takes.

Check 5, event side: THIN, expected. All 160 matched UKCS entities are Active in the register snapshot and there are 0 insolvency notices among them in the 2022 to 2024 linked Gazette sample. Operator insolvency is genuinely rare, and the 19 historic Treasury-backstop default events cited in the gap are older and mostly pre-date or fall outside the active-operator set and the on-disk Gazette window. RQ3 as a predict-the-default model has no positive class on the current disk. This is inherent rare-event structure: RQ3 needs a longer or hand-curated event history (the Gazette-and-administration hand curation the SPEC already flags as feasible for a few hundred operators) and the programme's class-conditional plus minimum-detectable-effect handling.

## What passes now, and what each research question needs

RQ1 (operator coverage-gap distribution, the headline) is constructible in principle today: physical liability is allocable from the equity-times-units register with the NSTA cost envelope as the weight, and provisions are machine-readable. It is currently limited only by solvency-panel depth (check 4).

RQ2 (did asset transfers move liability onto weaker balance sheets) is supported by the NSTA field partners report, which carries field-by-field equity history with operator flags and start and end dates, so transaction dates for the event study are observable; it shares RQ1's dependence on the deeper accounts panel.

RQ3 (distress indicators predicting the public-backstop default events) is the thin arm: no default events on the current disk, so it must be reframed onto a curated multi-year event history before it can carry a predictive claim.

## Why MARGINAL and not another verdict

Not BLOCKED: nothing here needs a user-side unblock. Every source is open bulk data with no account, login or wall; the Companies House filing-history API key is explicitly not required because the bulk Accounts product covers the design. Not FAIL: the join exists at 100 per cent and the provisions concept is demonstrably readable from a real operator filing, so neither failure condition (join absent, provisions unobservable) holds. Not PASS: two sides are thin on disk (solvency coverage 1.9 per cent, default events 0), so an honest gate cannot claim the full design is exercisable on the current data.

## To move MARGINAL toward PASS (orchestrator or infrastructure, no wall)

1. Download roughly twelve more Companies House Accounts Monthly Data zips to capture each operator's annual filing at least once (open, no registration; a volume decision beyond the 2 GB per-candidate cap).
2. Extend the shared iXBRL parser (05-paper-workspaces/_shared-infrastructure/code/ixbrl_parse.py) to extract core:ProvisionsForLiabilitiesBalanceSheetSubtotal and, where present, dimensioned provisions members.
3. Hand-curate an operator default and administration event history from The Gazette and public administration filings across a longer window for RQ3, since the population is only a few hundred operators.
