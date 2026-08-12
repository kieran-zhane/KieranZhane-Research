# UK39 Structural Breaks with Birthdays

**Working title:** Structural Breaks with Birthdays: How Often Do Detected Regime Changes in Administrative Data Coincide with the Data's Own Schema History?

**Wave:** 3 (headline wave) · **Scout id:** W3R-2 (WAVE3-REPLICATION.md) · **Selection:** WAVE3-INDEX.md, UK-39
**Axis:** methods (measurement for forecasting). **Countries:** United States, United Kingdom, France, Netherlands.
**Generalises:** UK-M4's central measurement finding, that an administrative field's population history is itself a measurement instrument: fields born mid-window manufacture what standard tools read as structural change, and any state built by OR-ing flags inherits the latest-born flag's start date.

## Gap

Every literature that partitions administrative data by time (regime-change credit modelling, policy evaluation on registers, climate-transition trend work) implicitly assumes the measurement instrument is older than the phenomenon. No cross-register quantification exists of how often that assumption fails, in which registers, and what it costs. UK-M4 established the pathology on one panel; this paper runs the census across registers in four countries and measures what fraction of statistically detected breaks coincide with schema events rather than economic events.

## Research questions

1. RQ1 (census): for each register, what is the field-level population history (populated rows per field per calendar year), and where are the field births, deaths and definition changes?
2. RQ2 (break coincidence): what fraction of Bai-Perron/CUSUM-detected breaks in the standard user-facing series built from these registers fall at documented schema events rather than economic events, restricted to upgrade-born events where a detected economic break is unambiguously spurious?
3. RQ3 (register design): do registers that re-version explicitly (France DPE, NL NTA 8800) protect their downstream literatures better than registers that introduce fields silently mid-panel (the GSE files), or is the failure user practice rather than register design?

## Lead datasets

| Register | Country | Instrument event | Access | Status 2026-07-23 |
|---|---|---|---|---|
| Freddie Mac SFLLD | US | borrower assistance / payment deferral field births mid-panel | on disk (39 GB, 1999-2025) | ON DISK |
| Fannie Mae SFLPD | US | same grammar, sibling register | Data Dynamics registration | user-side unblock (optional arm) |
| HMDA LAR | US | 2018 reporting expansion (dozens of fields at a stroke) | open, ffiec.cpb.gov | OPEN |
| UK EPC (E&W domestic) | UK | RdSAP schema vintages; UPRN release Nov 2020 [date withdrawn as an error, corrected 2026-08-12: the extract addition is November 2021 per the MHCLG change log; see the correction note at the foot of this file] | on disk (approx 20 GB, 2008-2026) | ON DISK |
| France DPE (ADEME) | FR | July 2021 reform, register explicitly re-versioned | open, data.ademe.fr | OPEN |
| Netherlands EP-Online | NL | NTA 8800 methodology switch, Jan 2021 | free instant self-service API key | user-side unblock (named) |

Optional seventh in-programme register: Gazette notice taxonomy (on disk).

## Nearest neighbours and delta

- UK-M4 (this programme): established the field-birthday pathology on one register and one panel; UK39 is its direct cross-register generalisation and converts the check (lesson 3m) into a named tool.
- Structural-break econometrics (Bai-Perron, CUSUM literatures): supplies the detection battery; never conditions on the schema history of the measurement instrument.
- Data-quality/schema-evolution literature (database community): documents schema drift but never connects it to econometric break detection or downstream published findings.
- Register-specific documentation notes (HMDA 2018 rule, ADEME re-versioning, NTA 8800): document single events; no cross-register quantification, no break-coincidence census.
Delta: first cross-register, cross-country quantification of break-birthday coincidence, with a reusable field-birthday audit tool and the six-register schema chronology as a citable data appendix. [This delta statement is superseded: the priority claim and the chronology-as-citable-appendix were withdrawn at the v2 adjudication, C10 OVERTURNED; see attacks/V2-RUN.md.] G3 re-scan mandatory before drafting (per WAVE3-INDEX standing rules).

## Pre-specified attack (from the scout file, fixed before any break test)

Reverse timing: a field is often born because of the phenomenon it records (CARES created forbearance recording because forbearance surged), in which case a break at the birthday is partly real. Discipline: classify every schema event, from register documentation alone and before any break test is run, as policy-coincident (field created by the event it records) or upgrade-born (schema change with no coincident phenomenon: HMDA 2018, DPE July 2021, NTA 8800 Jan 2021, RdSAP vintages, UPRN Nov 2020 [UPRN date withdrawn as an error, corrected 2026-08-12: November 2021 per the MHCLG change log; see the foot of this file]). The headline statistic is computed on upgrade-born events only. Second attack: multiple-testing control on break detection; the census reports the false-discovery arithmetic, never raw counts.

## Guardrails

- Public data only; no accounts; registration walls documented as user-side blockers (EP-Online API key is a named unblock, WAVE3-REPLICATION §9).
- Field births dated from register documentation where available; where a birth date cannot be documented, the field is measured but its event classification is marked undocumented rather than inferred.
- Novelty must rest on cross-register quantification and the downstream-literature audit, never on discovering documented changes (UK-12 novelty lesson).
- Field-birthday screening (lesson 3m) is the paper's own primitive and is applied to its own series.
- MDE arithmetic for any null claim (lesson 3f); estimator agreement before any no-signal claim (lesson 3n).
- SEED=0; least-favourable-cut abstract; verified references; house style (no em dashes, British spelling).

## Stage gates

- G0 (this gate): named identification checks on real data, one per register: (1) US GSE on disk, re-derive the field population-history table as the anchor; (2) HMDA, one pre and one post year sample showing the 2018 field-birth discontinuity; (3) France DPE, field population before/after the July 2021 re-versioning from ADEME data; (4) Netherlands EP-Online, the NTA 8800 switch, same; (5) UK EPC on disk, at least one field with a mid-window birth. Deliverable: the cross-register field-birthday table with counts by calendar year (the paper's Table 1).
- G1: full-file field x calendar-year population matrices for every register (the streaming-aggregate pattern); schema chronologies assembled from register documentation with citations.
- G2: the abstract-carrying statistic (share of detected breaks coinciding with schema events, upgrade-born subset) computed and attacked first: reverse-timing classification audit, multiple-testing control, break-detector sensitivity (Bai-Perron vs CUSUM vs binary segmentation).
- G3: novelty re-scan by topic and data source (structural breaks + data quality; schema evolution + econometrics; each register's documentation literature).
- G4: manuscript to IJF format; field-birthday audit tool released as the artefact; schema chronology appendix.
- G5: three-referee red team; least-favourable-cut abstract; response-to-reviewers.

## Target ladder

International Journal of Forecasting (UK-M4's venue; direct generalisation) -> Data & Policy -> Journal of Official Statistics.

## Correction note, 2026-08-12

This is a dated planning record and is otherwise left as written. Two corrections
are recorded here rather than silently rewritten above.

1. UPRN date. This file twice dated the addition of Unique Property Reference
   Numbers to the published E&W EPC extract to November 2020. That was an error,
   surfaced by the v2 adjudication's documentary sweep (attack A10, d = 2): the
   primary source, the MHCLG open-data service's change log at
   get-energy-performance-data.communities.gov.uk/guidance/changes-to-the-format-and-methodology,
   dates the addition to November 2021 in its "Publishing changes" section, verbatim
   "UPRNs (Unique Property Reference Numbers) were added to the data" (retrieved
   directly 2026-08-12). No sourced account of how the November 2020 figure arose
   is offered: the change log carried three dated entries at retrieval, the nearest
   earlier one September 2020, verbatim "EPC data was migrated to a new register",
   and none of them falls in November 2020. The in-line brackets above mark both
   occurrences.
2. Delta statement. The priority claim ("first cross-register ... quantification")
   and the offer of the schema chronology as a citable data appendix were withdrawn
   at the v2 adjudication (C10 OVERTURNED; programme novelty rule). The manuscript
   asserts neither.
