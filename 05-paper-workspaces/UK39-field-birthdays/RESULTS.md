# UK-39 RESULTS - structural breaks with birthdays (G1 + G2)

All numbers below are computed by the pipeline in `code/` on the real files and live APIs:
the full Freddie SFLLD performance files of 27 vintages (725,256,288 loan-months, on disk),
the full UK EPC domestic register (23,568,263 certificates across 15 year files, on disk),
the full DC HMDA files for 2017 and 2018 (62,272 records, `data/raw/`), and full-register
ADEME aggregations for both DPE generations (27,413,222 records, no sampling). Nothing is
carried over from Stage 0 except where a figure is labelled as such.

Scripts, all SEED=0 and deterministic, run in order:
`01_freddie_field_matrix.py` (1,104s, cross-vintage field matrix), `02_freddie_monthly_cross_vintage.py`
(590s, naive series and per-vintage birth check), `03_epc_field_matrix.py` (445s, full-file
93-column matrix), `04_hmda_field_matrix.py` (0.6s), `05_dpe_field_matrix.py` (260s, 270+
API aggregations), `06_headline_break.py` (4.6s, the named statistic and the battery),
`07_attack_chronology.py` (instant, the two attacks and the chronology), `08_table1.py`
(Table 1), `10_robustness_sc.py` (instant, the serial-correlation-robust HAC check),
`11_nl_ep_online_field_matrix.py` (38.8s, the EP-Online field-population matrix by
registration month), `12_nl_break_battery.py` (the Netherlands detector battery,
classification test and backfill test, importing the battery from `06_headline_break.py`
so the fifth register is computed under identical rules), and
`9x_redteam_fixes.py` (46s, the red-team corrections: the Dutch classification
identity recomputed field by field and diagnosed against the raw register, the
manufactured jump recomputed under both estimators for all five registers, the
Dutch backward test implemented rather than asserted, and the least-favourable-cut
rule re-run across every dimension the pipeline varies).
Machine-readable outputs: `results/freddie_field_matrix.json`,
`results/freddie_monthly.json`, `results/epc_field_matrix.json`, `results/hmda_field_matrix.json`,
`results/dpe_field_matrix.json`, `results/headline.json`, `results/attack.json`,
`results/schema_chronology.json`, `results/robustness_sc.json`,
`results/nl_ep_online_field_matrix.json`, `results/nl_ep_online_field_matrix_monthly.json`,
`results/nl_break_battery.json`, `results/redteam_fixes.json`; the refreshed
cross-register table in `data/processed/table1_field_birthdays.csv` (13 data rows).

Where `results/nl_break_battery.json` and `results/redteam_fixes.json` disagree,
`redteam_fixes.json` is the source of truth: it supersedes the Dutch
manufactured-jump estimator, the Dutch classification identity and the Dutch
backward test. The red-team corrections section at the foot of this file records
each correction and the claims withdrawn.

The Netherlands arm is now computed. EP-Online was retrieved on 2026-07-30 against a free
personal API key, read at run time from `.secrets/ep_online_key`, which is gitignored and
appears in no script and in no output; the complete file carries 6,185,693 certificates in
42 columns over 120 registration months. This is therefore a FIVE-register, four-country
headline. One licence caveat travels with it: data.overheid.nl records the EP-Online
webservice under no open licence, so the Dutch rows are analysed and reported as aggregates
and derived statistics only and are never redistributed.

---

## The statistic named before the attack

The abstract-carrying statistic, fixed in the docstring of `code/06_headline_break.py`
before any break test was run, is the manufactured-break magnitude: for one clean
upgrade-born field per cleared register, pre-named from the G1 matrices and the schema
chronology, the apparent structural change a naive analyst would report at the field's
birth date in the standard pooled series (missing coalesced to absent, which is what
pandas and SQL pipelines do), against a documented true change of zero, witnessed
within-register wherever a sibling field predates the birth. The battery is a global
single-shift sup-F mean-shift test (15 per cent trimming, Andrews) and an OLS-CUSUM, both
on the full sample, giving the DOMINANT break; binary segmentation reported in DETECTION
order (root split, then recursive children) with each F labelled by the subsample it was
computed on, because cross-recursion-level F values sit on different residual scales and
are not comparable; and a local sup-F on the 72 months around the documented event to
locate and size the birthday break even when it is only a secondary break globally. All
sup-F calls use 15 per cent trimming consistently and all p-values are seeded permutation
p-values (9,999 draws, floor 0.0001); a serial-correlation-robust HAC check is in
`code/10_robustness_sc.py`. The abstract carries the least favourable manufactured jump and
reports, honestly, that in the least favourable register no standard detector ranks the
birthday first.

## Finding 1 (headline) - every register manufactures its break on cue

Both estimators are now reported for every row (`results/redteam_fixes.json`,
`fix2_uniform_manufactured_jump`). D1 is the Section 4.1 statistic, the post minus
pre segment means at the detected break inside the local evaluation window. D2 is
the single month-on-month step at the event month, which is what the Dutch row
silently used in the first submission. D1 is the paper's statistic and carries the
headline; D2 is reported because it is the least favourable of the two.

| register | demo field | documented event | detected break | D1 jump | D2 step | perm p |
|---|---|---|---|---:|---:|---:|
| Freddie SFLLD | borrower_assistance_status_code | Release 25 (Sept 2020), backfill horizon 2014-01 | 2014-02 (local sup-F 760.5); a strong SECONDARY break, dominant break is 2020 COVID | +0.23 pp | +0.08 pp | 0.0001 |
| HMDA LAR (DC) | applicant_age_above_62 | Reg C 2015 rule, effective 2018-01-01 | 2018 (two-point discontinuity) | +15.25 pp [Wilson 95: 14.86, 15.65] | +15.25 pp | n/a |
| UK EPC | mains_gas_flag | RdSAP 9.92 go-live 2014-12-08 | 2014-12 exactly, dominant break (all detectors) | +71.21 pp | +48.36 pp | 0.0001 |
| France DPE | surface_habitable_logement | re-versioning 2021-07-01 | 2021-07 exactly, dominant break (all detectors) | +97.86 pp | +80.55 pp | 0.0001 |
| NL EP-Online | Energiebehoefte | NTA 8800 mandatory from 2021-01-01 | 2021-01 exactly, dominant break (all detectors) | +99.34 pp | +77.73 pp | 0.0001 |

The published range of +0.23 to +97.86 pp mixed the two estimators. Under D1 the
range is +0.23 (Freddie) to +99.34 (EP-Online), so the Netherlands and not France
is the ceiling; under D2 it is +0.08 (Freddie) to +80.55 (DPE). The floor is
Freddie under both, at +0.23 pp under the paper's own statistic and +0.08 pp under
the event-month step.

In four of the five registers the naive series breaks at the documented schema event
[this five-row demonstration framing is superseded at the v2 adjudication: the certified demonstration is the three-register Table of A1, see the v2 section at the foot of this file]
and nowhere nearby. Freddie is the exception in a second sense, now stated rather
than glossed: its detected break sits at the 2014-01 backfill horizon that the
September 2020 disclosure chose, seventy-nine months before the documented schema
event, and the schema event itself leaves no signature in the series at all. That
is the paper's own thesis in its sharpest form, and the earlier topic sentence
claiming all five break at the documented event is withdrawn.
In three of the four monthly registers the event break is the DOMINANT break in the
whole series by every standard detector (EPC: single-shift sup-F 7,406 at 2014-12, CUSUM
peak 2014-12, binseg root split 2014-12; DPE: single-shift sup-F 148,628 at 2021-07, CUSUM
peak 2021-06, binseg root split 2021-07; EP-Online: single-shift sup-F 71,311.6 at 2021-01,
CUSUM peak 2020-12, binseg root split 2021-01, on 120 months). Freddie is the honest
exception: there the
birthday is a strong SECONDARY break (local sup-F 760.5 at 2014-02), not the dominant one -
the dominant Freddie break under single-shift sup-F (2020-04, F = 146.6), OLS-CUSUM
(2020-03) and the binseg ROOT split (2020-04) is the genuine 2020 COVID assistance surge
(details in the least-favourable cut below). The true change at each event is zero by
documentation and by witness:

- Freddie: 0 of 308,661,711 loan-months from 2000-01 to 2013-12 carry an assistance code
  (a zero with Wilson 95 per cent upper bound 1.2e-8), then 0.23 per cent of loan-months
  from 2014-02. The witness series that predate the field say the phenomenon was old and
  declining at the birthday: the D90+ share stood at 1.52 per cent in 2014-01 and FELL by
  1.03 pp across the same local window (its own local break is 2013-10, not the birthday),
  and the modification-flag share was 1.9 to 2.5 per cent throughout. The naive series
  reports assistance beginning in 2014; the truth is that recorded assistance incidence
  was declining through a decade-old distress cycle.
- UK EPC: the flag's population goes 0.001 (2014-11), 0.580 (2014-12), 0.921 (2015-01),
  dating the documented 8 December 2014 go-live to the month, independently of the
  documentation. The witness (mains gas named in mainheat_description, populated from
  2012) moves from 82.3 per cent (2013 mean) to 80.5 per cent (2015 mean): gas penetration
  did not jump 71 points, the instrument did.
- France DPE: the naive exact-name share is 0.000 in June 2021 and 0.806 in July 2021
  (0.955 by August); the witness (floor area under either generation's name) is 96 to 100
  per cent throughout. Dwellings did not acquire floor areas in July 2021; the field name
  changed (surface_thermique_lot to surface_habitable_logement).
- NL EP-Online: the born field's populated share is 0.000 in every one of the 54 months
  before the event and 0.777 in 2021-01, dating the documented 1 January 2021 NTA 8800
  switch to the month. The witness (Energieklasse, the letter itself, populated 100.0 per
  cent before the event and 98.4 per cent after) shows the register measured dwelling
  performance continuously across the switch: dwellings did not acquire an energy demand
  in January 2021, the method that reports it did. The retired sibling EnergieIndex is the
  other half of the same event and is the paper's only DOCUMENTED field death, falling
  from 49.13 per cent before to 0.04 per cent after. The uniqueness claim is withdrawn:
  the E&W certificate register carries an undocumented death of the same kind
  (glazed_area and glazed_type run at 86.75 per cent of 2024 lodgements, 46.38 per cent
  of 2025 and 0.00 per cent of 2026), and the HMDA rule change carries counted ones.
  On the birth's own basis the Dutch death is smaller than the pooled figure suggests:
  within-month, EnergieIndex is 25.41 per cent in 2020-12 and 22.27 per cent in 2021-01,
  and 22.27 is exactly the month's old-method share, so the pooled 49.13 to 0.04 pp
  contrast spans a pre-existing multi-year decline and is labelled as a pooled pre/post
  mean throughout.
- HMDA: no within-register witness exists pre-2018, which is exactly the pathology; the
  truth rests on the rule's 2015 adoption date. The 62+ applicant share was not 0 in 2017
  and 15.25 per cent in 2018; the field was.

Least favourable cut, which is the abstract's number: the smallest clean manufactured
jump is Freddie's +0.23 pp, and on the Freddie full window NO standard detector ranks the
birthday first. Single-shift sup-F picks the genuine COVID assistance surge (2020-04,
F = 146.6), OLS-CUSUM peaks at 2020-03, and the ROOT split of binary segmentation also
picks 2020-04 (F = 146.6): all three agree the dominant break is the 2020 COVID surge, not
the birthday. The F = 1,280 that a naive binseg reader quotes for the birthday (2014-02) is
a CHILD-segment F, computed on the pre-COVID subsample 2000-01 to 2020-03, whose residual
standard deviation (0.044 pp) is about 13 times smaller than the full-sample residual
standard deviation the root split runs on (0.559 pp); F values from different recursion
levels sit on different residual scales and are NOT comparable, so ranking them against
each other is a residual-variance artefact, not a finding. Held to its own scale, the
birthday is a well-detected but clearly SECONDARY break (local sup-F 760.5 at 2014-02). The
honest abstract statement is therefore: in five of five cleared registers the naive series
contains a statistically detected break at the documented schema event (permutation
p = 0.0001 at the floor in all four testable registers), the manufactured jumps run from
[the permutation p and the five-register jump range in the line above are withdrawn at the v2 adjudication: the p is degenerate by C7 and the certified demonstration set is three registers]
+0.23 pp to +97.9 pp against documented true changes of zero, and in one register (Freddie)
the spurious birthday break shares the window with a genuine COVID break that DOMINATES it
under every standard detector, so only a schema chronology - not any F-ranking - surfaces
the birthday and tells the two apart. This strengthens the thesis: even when the spurious
break is not the loudest signal in the series, the population-history reading still
manufactures it exactly on the schema date, and no amount of detector sophistication
separates manufactured from genuine without the release documentation.

## The attack and its outcome: WEAKENED (the demonstrations survive, the census shrinks)

Attack 1, genuine-change contamination (a field born BECAUSE the phenomenon appeared).
Every candidate event from the G1 matrices was classified from register documentation
alone (`results/schema_chronology.json`, 12 classification rows) before the break tests:

- reporting_only (clean, headline-eligible): six documented events - Freddie
  borrower_assistance and estimated_loan_to_value, the HMDA 2018 expansion, the EPC
  RdSAP-9.92 go-live, the DPE re-versioning and the NL EP-Online NTA 8800 switch -
  recorded as eight clean-set classification rows (the EPC go-live spans three rows:
  mains_gas_flag; photo_supply; the glazed_area/glazed_type/heat_loss_corridor bundle).
  All five demonstrations sit in the clean set.

  The Dutch row is the one case where the classification is not adjudicated from
  documentation alone, because this register permits a stronger test and it was run.
  EP-Online stamps every certificate with the calculation method and release used, and the
  transition month contains both method families at once: 2021-01 holds 4,782 certificates,
  3,717 of them under NTA 8800 and 1,065 under the older methods. If the birth is
  reporting-only in the narrow sense of being determined by the instrument, the field's
  populated share must equal that month's NTA 8800 share. The test discriminates and it
  is NOT unanimous, and the earlier claim that it held at 0.0000 pp across all 120 months
  for every one of the ten born fields is WITHDRAWN. The corrected reading
  (`results/redteam_fixes.json`, `fix1_dutch_method_identity`):

  - the ten born fields carry three distinct monthly population patterns, not ten;
  - one pattern, carried by eight fields including the demonstration field
    Energiebehoefte, matches the month's NTA 8800 share exactly in all 120 months
    (maximum absolute deviation 0.0000 pp; 0.000016 pp in the event month);
  - the other two patterns fail: BAGPandIDs by up to 31.0614 pp (mean 7.2972, worst
    month 2023-12) and Temperatuuroverschrijding by up to 6.3883 pp (mean 1.1032,
    worst month 2025-09). Temperatuuroverschrijding was disclosed nowhere in the
    first submission;
  - both failures are diagnosed rather than asserted, on the raw file. Within NTA
    8800 certificates, Temperatuuroverschrijding is carried by 100.000 per cent of
    residential basic assessments, 96.418 per cent of residential detailed
    assessments, 64.877 per cent of non-residential basic and 57.361 per cent of
    non-residential detailed ones, and by 100 per cent of certificates under the
    2020, 2022 and 2023 releases against 94.464 per cent under 2024 and 93.947 per
    cent under 2025. BAGPandIDs is a building-register identifier carried by 86.659
    per cent of residential and 91.029 per cent of non-residential NTA certificates,
    and by 1,042 pre-event certificates in 53 of the 54 pre-event months, all of
    them under the older calculation methods;
  - BAGPandIDs had already failed the pre-declared structural-zero screen and was
    excluded from the demonstration on that ground. Applying the same screen to the
    identity population is the consistent treatment and was not done. Nine fields
    pass the screen; eight of those nine satisfy the identity exactly and
    Temperatuuroverschrijding still fails, so the exclusion does not rescue the
    unanimity claim;
  - the identity can bind materially in ONE of the 120 months. Fifty-four months
    carry only old-method certificates, 48 only new-method ones, and of the 18
    mixed months only 2021-01 has a minority family above 1 per cent (22.271 per
    cent of 4,782 certificates). In a single-family month the identity reduces to
    the field being wholly populated or wholly empty.

  What the test can and cannot do is now stated: it discriminates population
  determined by the instrument version from population conditional on the dwelling,
  and two of the three patterns show it discriminating. It cannot on its own
  falsify phenomenon-linkage for a field that only the new method computes, because
  a genuinely new phenomenon observable only under the new method would satisfy the
  identity exactly. The reporting_only classification therefore rests on the
  documentary reading and on the Energieklasse witness, with the identity as
  corroboration for one of the three population patterns.
- phenomenon_linked (EXCLUDED): Freddie payment_deferral_flag (the deferred payment
  plan is itself a servicing solution rolled out in the window it records: disaster
  relief 2017 onwards, COVID deferral 2020) and delinquency_due_to_disaster (material
  population begins with the 2017 hurricane season). Payment deferral was UK-M4's
  exemplar; it does not survive its own paper's classification discipline and is out
  of the headline. That is the real cost of the attack.
- lifecycle_mechanical (excluded, and a census refinement): the 14 Freddie fields first
  populated 2000-2001 (liquidation outcomes, expenses, modification costs) are loan
  seasoning after the 1999 window start, not schema events. A field-birthday audit that
  reads population histories without a lifecycle model would report 18 of 32 Freddie
  fields as mid-window births; the documented schema events number 4 releases.
- undocumented (measured, not classified): ONE classification row, EPC tenure (a 26 to
  100 per cent ramp, 2012-2015). `results/schema_chronology.json` carries 12
  classification rows in total, 8 reporting_only, 2 phenomenon_linked, 1
  lifecycle_mechanical and 1 undocumented. The six silent births inside the NEW DPE
  register (below), and the four undocumented Dutch movements found by the rebuilt
  backward test, are census items rather than classification rows; the earlier
  narrative that counted them as a second undocumented classification row
  double-counted them and is corrected.

Attack 2, backfill (retro-population breaks the birth-date reading). Each demonstration
field passes: Freddie assistance shows the identical first populated month (2014-01) in
all 15 vintages originated before the horizon, at cohort ages 0 to 15 years, which a
calendar disclosure event predicts and a lifecycle or vintage artefact contradicts;
EPC mains_gas_flag has structural zeros across 2012-2013 on the full file; DPE
surface_habitable_logement is structurally absent from the frozen old-register schema;
the HMDA 2017 schema structurally lacks the 2018 fields; and EP-Online's Energiebehoefte
carries exact structural zeros in all 54 months and 2,695,634 certificates before the
event (a zero with Wilson 95 per cent upper bound 1.4e-6), as do nine of the ten born
Dutch fields. The tenth, BAGPandIDs, carries a trace population in 53 pre-event months and
is therefore NOT a clean structural zero; it is excluded from the demonstration on that
ground and reported here rather than quietly dropped. A threat specific to the Dutch
register is named separately and does not defeat the test: the complete file is a
current-label snapshot, so pre-2021 months contain only certificates still current at 1
July 2026 (393,828 in 2020-12 against 4,782 in 2021-01), which attenuates COUNTS but
cannot manufacture a populated field where the method defining it did not yet exist. The
measurement used throughout is the within-month populated share, never a count, which is
precisely why. But the attack lands hard on the general method, in three registers:

| exhibit | documented event | what population history shows |
|---|---|---|
| EPC uprn, uprn_source | added to the extract 2021-11 | 97 to 99 per cent populated in EVERY lodgement year back to 2012 |
| DPE old-register latitude, longitude, geo_adresse | publication-time geocoding | flat 0.82 share across 2014-2021 lodgement years |
| Freddie zero_balance_removal_upb, delinquent_accrued_interest (Release 24, 2020-04), current_month_modification_cost (Release 28, 2021-07) | columns added 2020-2021, fully backfilled | population onsets 1999-2000: the schema events are invisible and a naive reading misdates them by two decades |
| NL EP-Online, 42 columns | NTA 8800 mandatory 2021-01, five documented releases (2020, 2022, 2023, 2024, 2025) | 7 of 17 testable event-linked fields are misdated; 4 candidate events of at least 5 pp sit at months with no documented event, two of them at -71.35 pp and -68.61 pp |

The Dutch row of this table is new and replaces a hard-coded pass. The first
submission wrote the Dutch backward test as two literals in
`code/12_nl_break_battery.py` lines 264 to 276, `documented_events_in_this_register`
1 and `documented_events_contradicted_by_population_history` 0, with no population
history read and no comparison performed. That is an attack that could not fail and
it is WITHDRAWN together with the claim it supported, that the Netherlands joins the
mortgage-application register as one of two registers in which population history
dates the schema event correctly on its own [that claim is withdrawn]. The test is now implemented in
`code/9x_redteam_fixes.py` (`fix3_dutch_backward_test`) and it fails:

- the field set attributed to the event is derived from the register's own
  certificate-level method stamp rather than from a list: 19 of the 42 columns are
  populated on no old-method certificate and on at least one new-method certificate.
  Two never reach the 1 per cent populated-share threshold used for the certificate
  and French censuses and are not put to the dating test, leaving 17;
- of those 17, population history alone dates 10 to 2021-01 under both naive rules
  (the month of the largest month-on-month move, and the first month at or above a
  1 per cent share). Seven are misdated: Projectnaam, Projectobject, the four Eis
  fields and AandeelHernieuwbareEnergieEMGForfaitair, whose largest movements fall
  in 2021-02, 2022-06, 2022-08 and 2024-01;
- running the paper's own single-shift sup-F at 15 per cent trimming on each of the
  42 columns finds 27 candidate events with a segment-mean jump of at least 5 pp:
  13 at the documented event month, 10 within one month of it, and 4 at months
  carrying no documented schema event. Two of those four are of headline magnitude,
  AandeelHernieuwbareEnergieEMGForfaitair at -71.35 pp in 2022-06 and
  PrimaireFossieleEnergieEMGForfaitair at -68.61 pp in 2024-07;
- the join the paper recommends is then run inside the data, because this register
  stamps the release on every certificate. Three of the four undocumented movements
  coincide with a new NTA 8800 release taking a majority of the month's
  certificates (2022-06 for the 2022 release, 2024-07 and 2024-08 for the 2024
  release). One, BAGPandIDs at +5.05 pp in 2024-01, is left unexplained.

That result is worse for the withdrawn claim and better for the paper's method
claim. What would have confirmed the original claim was every event-linked field
dating to 2021-01 under both rules with no column moving materially at any other
month. That outcome was available to the test and the data did not produce it.

Verdict on the named statistic: SURVIVES both attacks, with its Dutch value
corrected from +77.73 pp to +99.34 pp under the paper's own Section 4.1 estimator
and both estimators now reported for all five rows. Verdict on the paper's census
around it: WEAKENED, in three specific ways that the abstract must carry: (i) two
of the four Freddie instrument births, including the UK-M4 exemplar, are
phenomenon-linked and leave the clean set; (ii) population history alone cannot
date documented schema events in FOUR of the five registers, not three, once the
[the four-of-five count is superseded at the v2 adjudication: A3's controlled rerun certifies two failing registers of the four with monthly pre-event history, the French and Dutch registers passing all three dating rules]
Dutch backward test is actually run, so the audit tool is redefined as a join of
population histories to release documentation and to any instrument stamp the
register carries; the one register that passes, HMDA, passes because it has two
annual points and no pre-event history in which a contradiction could appear, so
the backward test has no power there; (iii) the Dutch classification identity holds
for one of the three population patterns among the born fields and fails for two.
The weakening carried by earlier versions of this file, that the NL register was
data-unverified so the cross-country claim was three countries and not four, remains
retired: the Dutch arm is computed and the reach is four countries across five
registers. Overall G2 outcome: WEAKENED, on the three surviving grounds.

## Finding 2 - the Freddie births are backfill horizons of one 2020 disclosure, and that reframes the anchor

The Stage-0 and UK-M4 reading dated the assistance and deferral fields to 2014 and 2016.
The register's own release notes (January 2026 edition, retrieved 2026-07-24) date the
schema event differently: Release 25 (September 2020) added the disclosure of delinquency
due to disaster, of the borrower payment relief option (forbearance, repayment plan,
trial modification), and of the deferred payment plan flag, all in one release, with
values backfilled to fixed horizons (delinquency_due_to_disaster 2014-04,
borrower_assistance_status_code 2014-01, payment_deferral_flag 2016-11); Release 21
(October 2018) added Estimated LTV "calculated for cycles on or after April 2017". The
population starts every user sees are therefore backfill horizons of disclosure events
dated years later. No release documentation from 2014 dates the 2014 break, because
nothing happened to the register in 2014. A naive analyst cannot rescue the birthday
reading by consulting contemporaneous documentation; the chronology has to be assembled
release by release. The cross-vintage identity (15 of 15 pre-horizon vintages first
populate in exactly 2014-01) is what proves the horizons are calendar facts of the
published file rather than cohort effects.

## Finding 3 - the EPC full file dates the RdSAP 9.92 event to the month and triples its field count

The full-file census (23,568,263 certificates, all 93 columns, replacing the Stage-0
sample) finds five fields born at the RdSAP 2012 (9.92) go-live, three of them invisible
to the Stage-0 sampled subset: mains_gas_flag, photo_supply, glazed_area, glazed_type
(all 0.0 per cent in 2012-2013, 3.3 per cent in 2014, 86 to 89 per cent from 2015) and
heat_loss_corridor (conditional on flats, plateau 19 per cent). The monthly series dates
the event at 2014-12 exactly (population 0.11 per cent in November 2014, 58.0 per cent in
December, 92.1 per cent in January 2015), agreeing with the documented go-live of
8 December 2014; the December value is the within-month mixture the go-live date implies.
Stage-0's sampled shares for the two known fields reproduce on the full file to 0.1 pp.
The UPRN backfill is quantified on the full file: 98.7 per cent of 2012 lodgements carry
a UPRN although the field entered the extract in November 2021 (the backfill point is
unchanged: the field entered the published extract years after the 2012 lodgements it now
carries. An earlier revision of this line attributed the addition to a September 2020
population of UPRNs from AddressBase; that attribution is withdrawn as unsourced, and the
change log's own September 2020 entry reads "EPC data was migrated to a new register").

## Finding 4 - explicit versioning helps at the seam and fails inside the version (RQ3)

The DPE re-versioning is total: 22 fields become 230 (219 queryable by the _exists_
endpoint, 11 description fields rejected by the API and recorded as such), with 7 names
surviving of which 4 are platform housekeeping and only 3 substantive. The register
declares the seam in its own dataset titles, which is the best disclosure design in the
set, and the demonstration break is still manufactured the moment a user pools by exact
field name across generations, which published DPE splices do. Inside the new register,
the census finds six fields born silently AFTER the 2021 re-versioning, with no schema
[the six-birth census is withdrawn at the v2 adjudication: under A4's composition control two candidates survive, and the silent-birth claim is OVERTURNED]
annotation: numero_dpe_immeuble_associe, facteur_couverture_solaire_n1,
cop_generateur_n1_ecs_n1, type_energie_climatisation (all 2022),
surface_totale_capteurs_pv (2024), nombre_module (2026). Explicit versioning at reform
time does not prevent silent mid-version births; register design mitigates but user
practice still decides (RQ3's answer is both, and it is now computed rather than
hypothesised). The volume series is separately contaminated at the seam by a real
anticipation phenomenon (194,360 old-register lodgements in June 2021 against 104,714
pooled in July): volume breaks at the seam are partly genuine, which is why the
demonstration uses a field-presence share, and why seam-month volume series should never
enter a break test at all.

## Finding 5 - HMDA is the cleanest natural experiment and the least testable

Fields born at a stroke on 2018-01-01 under a rule adopted in October 2015. The
computed schema counts are 46 field names in 2017 and 99 in 2018, of which 11 names
are shared, 35 of the 2017 names are absent from 2018 and 88 of the 2018 names are
absent from 2017. The published figure of 59 births is WITHDRAWN: it is a literal in
`code/07_attack_chronology.py` that no script reproduces, and it does not follow from
the counts, since 88 new names less 30 renames is 58 and not 59. No rename map exists
in the pipeline, so the rename-adjusted split of 58 births and 5 deaths is a
documentary judgement and is labelled as one; the computed statement is 88 new names
and 35 disappearing names. The full-field matrix shows the partial-exemption
regime stamped into the birth cohort: 2.11 per cent Exempt tokens in most new financial
fields, 0 in applicant_age. Populated shares of the new fields at birth run from zero
(the fourth and fifth repeat-ethnicity slots, structurally rare) through 20 to 66 per
cent for the priced-loan fields to 100 per cent (applicant_age), so the birth is not
one event but a population spectrum, which any birthday audit must record per field.
The limitation is structural: with annual files and one pre-year on disk the DC series
is two points, so the demonstration is a discontinuity with a Wilson interval, not a
break test, and the 15.25 pp jump is a DC number, not a national one (the schema census
is national by construction; the populated shares are not).

## Finding 6a - the Netherlands supplies the paper's only field DEATH, and its cleanest classification warrant

The Dutch register contributes three things the other four do not.

The first is a field death. One schema event manufactures a positive break in ten series
and a negative break in two: EnergieIndex and EnergieIndexEMGForfaitair, the pre-NTA 8800
performance indices, fall from 49.13 per cent populated before the event to 0.04 per cent
after. Every other event in this paper births fields; this one retires them, and a naive
pooled reading of a dying field manufactures a downward regime change of the same kind and
for the same reason. The death dates one month later than the birth, at 2021-02, and the
reason is on the record rather than glossed: January 2021 still carried a tail of
old-method registrations, 1,065 of the month's 4,782 certificates, so the largest single
month-on-month fall lands in February even though the event is January. That is a general
warning about dating a death from its largest fall, and the method series says so directly.

The second is a classification test rather than a classification adjudication, which
no other register in the set permits, and which is now reported at its true and
non-unanimous value: of the three population patterns carried by the ten born fields,
one matches the month's NTA 8800 share exactly in all 120 months and two do not. The
corrected statement, the diagnosis of the two failures and the informative-month
count are in the attack section above. The test is worth more, not less, for having
failed twice: it is the one place in the paper where a classification could have been
contradicted by data, and in two of three patterns it was.

The third is a register-design observation that generalises, and it is now demonstrated
rather than asserted. NTA 8800 is re-released annually and the register records the
release on every certificate: the file carries the 2020, 2022, 2023, 2024 and 2025
releases, first taking a majority of the month's certificates in 2021-01, 2022-06,
2023-07, 2024-07 and 2026-06 respectively. Three of the four population movements that
population history alone would date to an undocumented month are resolved by joining to
that stamp. This is the paper's proposed audit method working inside a single register,
and it is the reason the Dutch arm belongs in the paper even though it fails the
population-history-alone test.

Two limits on the Dutch arm, stated as limits, with one earlier limit corrected. The
register carries one documented methodology switch, but it does carry a sequence of
five documented method releases stamped on the record, so the earlier statement that it
supplies no chronology of its own is withdrawn; what it supplies no chronology of is
schema additions with dated release notes. And the complete file is a current-label
snapshot: superseded certificates are purged, so a pre-event month contains only the
certificates still current at 1 July 2026, 393,828 in 2020-12 against 4,782 in 2021-01.
That attenuates counts and is a genuine threat to any count-based series, which is why
no count-based series is used for the birth; a within-month populated share cannot be
manufactured by survivorship for a field belonging to a method that did not yet exist.
The defence is narrower than it was stated, and the narrower form is the correct one:
it protects the birth from an exact structural zero and it does NOT protect the death
series or the Energieklasse witness, both of which are exposed to survivorship
reweighting because survival can correlate with method. Those two are reported subject
to that exposure.

## Finding 6 (forecasting) - the artefact corrupts a real-time forecast

Computed by `code/09_forecasting_demo.py` (SEED=0), output in `results/forecasting_demo.json`,
figure in `figures/fig_forecasting_demo.png`.

Target: the Freddie D90+ serious-delinquency share (loan-months 90 or more days past due
over all loan-months), a genuine forecastable distress series, not the degenerate born
field. The model is a direct h-step OLS AR(p) with an intercept, lag order chosen by AIC
over {1,2,3,4} at each origin in real time, expanding window, evaluated over target dates
2014-02 to 2019-12 (pre-COVID, so the genuine 2020 break is excluded from the evaluation).
The analyst monitors the naive borrower-assistance share (the born field) for breaks.

The real-time monitor has been rebuilt because it did not obey the paper's own
trimming rule. `code/09_forecasting_demo.py` scans with a fixed five-observation edge,
not the 15 per cent trimming Section 4.2 states is applied throughout, and it
evaluated six hand-picked origins while the text said every origin. Both are now
corrected in `results/redteam_fixes.json` (`fix4_least_favourable_forecasting`). The
scan now runs at all 71 origins from 2014-02 to 2019-12 under both rules. Under the
five-observation edge the argmax is 2014-01 or 2014-02 at 67 of the 71 origins, first
at 2014-06, with F from 1,292.5 (2019-12 origin) to 7,525.5 (2015-06 origin); the
earlier statement of that range as 1,293 to 5,249 was wrong. Under the paper's own 15
per cent trimming the 2014 break is inside the end-trim region and is invisible until
the 2016-06 origin, after which it is the argmax at all 43 remaining origins.

That changes the headline. Two pipelines differ in one thing: the schema-naive analyst
resets its estimation window when its monitor fires, discarding pre-2014-02 history,
while the schema-aware analyst, told by the field-birthday audit that 2014-02 is a 2020
backfill artefact, does not reset. With a post-crisis estimation start (2011-01) and
the reset acted on at the first origin the paper's own trimming rule admits (2016-06),
the spurious reset raises one-step RMSFE by 10.5 per cent (n=70, Diebold-Mariano 1.098,
[the forecasting COST framing is withdrawn at the v2 adjudication: C8 certifies the result as a null, DM 1.1945 under Newey-West lag 4 with MDE_pc 14.78 at 80 per cent power]
one-sided p about 0.14) and MAFE by 4.3 per cent. The 17.4 per cent previously reported
(0.02638 aware to 0.03097 naive, n=64, DM 1.577, one-sided p about 0.06) is what the
unregistered five-observation edge rule gives, and it is now labelled as such rather
than as the headline.

The full grid is reported because the result is conditional and fragile, and the
fragility is the finding rather than a footnote:

| cut | RMSFE increase | MAFE | DM |
|---|---:|---:|---:|
| headline, reset deferred to the first origin the 15 per cent rule admits (2011-01, h=1) | +10.5 pc | +4.3 pc | 1.10 |
| the same with a 36-month minimum post-reset window | +11.85 pc | +5.5 pc | 1.13 |
| five-observation edge rule as first submitted (2011-01, h=1) | +17.4 pc | +8.5 pc | 1.58 |
| 2011-01, h=3 | +14.7 pc | +8.8 pc | 0.89 |
| 2011-01, h=6 | -6.3 pc | -6.5 pc | -0.43 |
| 2012-01, h=1 / h=3 / h=6 | +17.5 / +22.9 / +8.3 pc | +8.3 / +19.9 / +20.7 pc | 1.56 / 1.27 / 0.64 |
| 2013-01, h=1 | +14.0 pc | +3.2 pc | 1.45 |
| 2013-07, h=1 | -4.0 pc | -8.5 pc | -0.80 |
| 2008-01, h=1 / h=3 / h=6 | +3.9 / -18.7 / -52.1 pc | -9.4 / -35.4 / -57.1 pc | 0.27 / -1.30 / -3.43 |
| lag order fixed at 1 for both pipelines | +0.7 pc | -3.1 pc | 0.12 |
| lag order fixed at 2 for both pipelines | +17.4 pc | +12.0 pc | 1.77 |
| 60-month minimum post-reset window | -3.5 pc | -0.5 pc | -0.35 |
| dropping the single largest loss month (2017-12) | +9.3 pc | +5.0 pc | 1.36 |
| dropping the three largest loss months | +1.7 pc | +0.6 pc | 0.42 |

Four disclosures follow, and all four go against the result. The mechanism is a lag
order effect: with the lag order fixed at one for both pipelines the cost is +0.7 per
cent, and with it fixed at two it is +17.4 per cent, so what the reset costs is the
model the criterion can no longer support on a truncated sample. The loss is
concentrated: 93.3 per cent of the summed squared-error loss differential comes from
three of the 64 evaluated months (2017-12, 2014-11 and 2014-09), and dropping 2017-12
alone halves the headline. The sign reverses not only under a crisis-spanning window
but at a six-month horizon with the paper's own post-crisis start (-6.3 per cent) and
at a mid-2013 start (-4.0 per cent), so the estimation start is a free parameter that
was not pre-specified and must be listed as one. And the least favourable cut in the
grid is -52.1 per cent, which the abstract must carry alongside the headline rather
than in prose. The danger remains specific to the two stated conditions, an artefact
break that dominates the monitored predictor in real time before any genuine later
break, and a target whose discarded history is same-regime; what is now stated is that
those conditions are necessary and that within them the effect is moderate,
concentrated and not significant at conventional levels.

## Table 1

`data/processed/table1_field_birthdays.csv` carries 13 data rows: register, documented
schema event with citation anchor, computed population birth, attack-1 classification,
attack-2 backfill verdict, and the manufactured jump where the row is a clean
demonstration. The header of this file previously gave 13 and this section 12; 13 is
correct. The chronology with full citations and quotes is
`results/schema_chronology.json`, which carries 12 classification rows.

---

## Provenance, caveats and known limits

- Data. Freddie SFLLD on disk (27 vintages, one per origination year, Q3 preferred:
  725,256,288 loan-months; the full 107-quarter file set would add nothing to calendar
  coverage, and the vintage list is recorded in the outputs). UK EPC on disk (15 year
  files, 23,568,263 certificates, lodgement years 2012-2026). HMDA DC 2017/2018 files
  with sha256 in `data/raw/MANIFEST.md`. ADEME aggregation API retrieved 2026-07-23/24
  (old register frozen since 2022-12; new register accretes monthly). No new bulk
  downloads at G1; the 2 GB per-paper cap is untouched. No accounts, no walls.
- The NL arm is computed on the EP-Online complete file, retrieved 2026-07-30 against a
  free personal API key held outside the repository. Two limits bound it. The file is a
  current-label snapshot, so pre-event monthly counts are attenuated survivors and only
  within-month populated shares are used; and the register is published under no open
  licence, so Dutch rows are reported as aggregates only and never redistributed. The
  register carries one documented schema event, not a sequence, so it supplies a
  demonstration and a classification test but no chronology of its own.
- The permutation null treats the series as exchangeable under H0, which parallels the
  i.i.d. error assumption of the textbook battery but is not robust to strong serial
  correlation. Because a permutation of raw values is exchangeable only under i.i.d.
  errors and is anti-conservative for persistent share series, `code/10_robustness_sc.py`
  adds a serial-correlation-robust check: a Newey-West (HAC, Bartlett kernel, automatic
  lag 4) Wald test on the shift dummy at the documented break date for the two persistent
  large-jump demonstrations - the same asymptotic sup-F-at-a-known-break machinery of
  Andrews (1993) that the paper cites. The HAC Wald statistics are 10,086 (EPC
  mains_gas_flag, 2014-12) and 51,090 (DPE surface_habitable_logement, 2021-07) against a
  chi-square(1) 5 per cent threshold of 3.841 - three to four orders of magnitude above
  it. With the jumps running 17 (EPC) and 44 (DPE) residual standard deviations, the break
  conclusion is p-INDEPENDENT and does not turn on the serial-correlation assumption
  (`results/robustness_sc.json`). Freddie is treated separately: its manufactured jump is
  small (+0.23 pp) and its permutation p is NOT serial-correlation-robust, so the true
  warrant for the Freddie birthday is not a break-test p at all but the structural zero
  (0 active-assistance loan-months in 308,661,711 loan-months, 2000-01 to 2013-12, Wilson
  95 per cent upper bound ~1.2e-8), already in `results/headline.json`. Only five pre-named
  tests feed the headline, so multiple-testing arithmetic is trivial (Bonferroni at 5
  leaves all five at the floor) [withdrawn at the v2 adjudication: with the permutation p
  degenerate by C7 the Bonferroni arithmetic is vacuous and carries no weight]; the census
  battery around them reports F statistics, not p-based counts.
- Trimming is applied consistently at 15 per cent (Andrews) across the global, binary-
  segmentation and local sup-F calls (`code/06_headline_break.py`); an earlier version used
  no trimming inside the binseg and local calls. Re-running the local and witness sup-F
  tests at 15 per cent moves none of the substantively used break locations (Freddie D90
  witness 2013-10, Freddie modification witness 2013-03, EPC gas witness 2016-07, DPE area
  witness 2022-10, and every demonstration break are all well interior to their windows),
  so no reported break location changes.
- Witness series are held to the same battery and their movements are reported, not
  hidden: at these sample sizes every wobble is statistically significant, so the
  comparison metric is magnitude (largest witness movement in any demonstration window:
  3.3 pp, against manufactured jumps of 15 to 98 pp everywhere but Freddie). For the
  Freddie witness reading (distress declining at the birthday), the MDE at 80 per cent
  power for a birthday jump in the D90 witness is 0.17 pp against the observed -1.03 pp
  move, so the witness is powered for the claim made of it. The Freddie manufactured
  jump (+0.23 pp) is smaller than the witness movement; its force is the exact zero it
  starts from (an event-study contrast of 0 in 308.7m loan-months against 2,469,037
  assistance loan-months after), not its size.
- The Freddie naive series pools 27 vintages with cohort weights that change over
  calendar time (an unavoidable property of the vintage-file design, shared by any
  pooled read); the demonstration statistic is a share within observed loan-months, so
  composition affects the level of the post-birth share, not the existence of the
  pre-birth zero.
- HMDA is DC only and 2017-2018 only; the manufactured jump is a state number and a
  two-point discontinuity. Extending to the national files and to 2019-2024 is a G4
  cost decision (the national LAR runs to tens of GB against the programme cap).
- The 11 DPE description_* fields rejected by the _exists_ endpoint are recorded as
  unqueryable, not as unpopulated; the six post-2021 silent births were screened at a
  1 per cent populated-share threshold, the same threshold as the EPC census.
- Undocumented events (EPC tenure ramp, the six DPE silent births) are measured and
  marked undocumented, never inferred into the chronology (programme rule).
- French field names are kept as-is with a translation mapping in
  `results/dpe_field_matrix.json`; key terms: date_etablissement_dpe = date the
  certificate was established, surface_habitable_logement = habitable floor area,
  surface_thermique_lot = thermal floor area of the lot.
- Determinism: SEED=0 throughout; the only stochastic element is the seeded permutation
  battery; `06_headline_break.py` reproduced identical output on a second run (4.6s).
- What the design cannot support yet: the break-coincidence CENSUS rate (the fraction of
  all detected breaks in standard user-facing series that coincide with schema events,
  RQ2) is not computed here; G2 established the per-register demonstration and the
  classification machinery it needs. The census rate requires the downstream-literature
  series inventory and is the next gate's work, with the multiple-testing arithmetic
  specified in the SPEC.
- Extent language corrected: the Freddie leg is a full read of 27 origination-year
  vintages, one third-quarter file per year, and not of the register's roughly 107
  quarterly files. The blanket phrase "computed at full file or full register" is
  withdrawn for that register, because the omitted quarters affect cohort composition
  even though they add nothing to calendar coverage, and the demonstration statistic is
  a composition-weighted share.

---

## Red-team corrections

The red team returned CLAIM_FAILS over 96 checked claims with three material failures,
two referees at major revision and one at reject. Everything below is recomputed in
`code/9x_redteam_fixes.py` and frozen in `results/redteam_fixes.json` (46s, SEED=0,
deterministic, one pass over the 6,185,693-certificate Dutch file for the diagnoses and
the instrument-stamp join). Where this section and an older results file disagree, this
section and `redteam_fixes.json` govern.

### The three material failures

M1, the Dutch classification identity. Claimed at 0.0000 pp across all 120 months for
every one of the ten born fields; true for 8 of the 10, which carry ONE population
pattern between them, while BAGPandIDs (31.0614 pp, worst month 2023-12) and
Temperatuuroverschrijding (6.3883 pp, worst month 2025-09) each carry their own pattern
and fail. Restated, diagnosed on the raw file and bounded to the one month in which it
can bind materially. Detail in the attack section above.

M2, the Netherlands manufactured jump. Computed as a month-on-month step while the other
four rows used the Section 4.1 segment-mean difference. All five rows are now reported
under both estimators. Under the paper's own statistic the Dutch value is +99.34 pp and
not +77.73, so the range top is the Netherlands and not France, and the abstract's range
of +0.23 to +97.86 is replaced.

M3, the Dutch backward test. Written as two literals with no data read. Implemented,
run, and it fails; the "two of five" count is withdrawn. Detail in the attack section
above.

### Claims withdrawn

1. Withdrawn: that the born fields' populated share equals the month's new-method share in all 120 months at 0.0000 pp for every one of the ten born fields. Restated to the eight fields, one pattern, for which it holds.
2. Withdrawn: that the Netherlands joins the mortgage-application register as one of two registers in which population history dates the schema event correctly on its own, and the "two of five" count that depended on it. This file's earlier statement that population history alone is defeated in four of the five registers is itself superseded at the v2 adjudication: A3 certifies two failing registers of the four with monthly pre-event history.
3. Withdrawn: that the manufactured jumps run from +0.23 to +97.86 pp as one statistic across five registers.
4. Withdrawn: that in all five cleared registers the naive series breaks at the documented schema event. In the mortgage-performance register it breaks at a backfill horizon seventy-nine months before the documented event, which leaves no signature at all.
5. Withdrawn: that the Dutch event supplies the paper's only field death. It supplies the only documented one.
6. Withdrawn: that 59 mortgage-application fields are born at a stroke and that 59 is a floor. The computed counts are 88 new names and 35 disappearing names against the two schemas; at the v2 adjudication the certified minimum over three normalisations is 68 new names (winning rule N-c).
7. Withdrawn: that two events are classified undocumented. One classification row is.
8. Withdrawn: that the five registers are computed at full file or full register. Four are; this file's mortgage-performance leg is a full read of 27 origination-year vintages, and the v2 adjudication separately rebuilt all 107 quarterly vintages (2.8 billion loan-months) for its cross-vintage and dating attacks.
9. Withdrawn: that the forecasting headline is +17.4 per cent, and, at the v2 adjudication, the forecasting COST framing altogether: C8 certifies a null (DM 1.1945, MDE_pc 14.78) and no cost figure of any size is claimed.
10. Withdrawn: that the Dutch register carries one documented schema event and no chronology of its own. It carries five stamped method releases.
11. Withdrawn: that the within-month share defence covers every Dutch measurement. It covers the birth from a structural zero; the death series and the Energieklasse witness are exposed to survivorship reweighting.

### The least-favourable-cut rule, re-run end to end

The rule was applied to the manufactured jump and not to the paper's other two
abstract-carrying numbers. It is now applied mechanically over every dimension the
pipeline varies (`fix4_least_favourable_magnitude`, `fix4_least_favourable_forecasting`).

Magnitude, 22 cells over five registers, two estimators, three local-window half-widths
(24, 36, 48 months), two naive column definitions in the certificate register and all
ten fields in the Dutch clean set. The least favourable cell is Freddie under the
event-month step at +0.0753 pp; under the Section 4.1 statistic the floor is Freddie at
+0.2309 pp and the ceiling EP-Online at +99.3376 pp. The window half-width moves nothing
material (Freddie +0.2309 to +0.2547; EP-Online +99.01 to +99.50). The certificate
register's populated-share column gives +84.39 pp against the Y-share column's +71.21
pp, and which column carries the jump and which carries the dating is now stated. Nine
of the ten Dutch clean-set fields give an identical +99.3376 pp and BAGPandIDs +84.07 pp,
so the choice of demonstration field inside that set does not move the ceiling.

Forecasting, 24 cuts over estimation start, horizon, lag rule, minimum post-reset
window, the origin at which the reset is acted on and the monitor's trimming rule. The
least favourable cut overall is -52.1 per cent (2008-01 start, h=6, DM -3.43); the least
favourable within the paper's own stated scope condition of a post-crisis same-regime
start is -6.3 per cent (2011-01, h=6). Both are now in the abstract rather than in
prose.

### Attacks retained, and what would overturn each

- The Dutch within-month method identity. Overturned by any born field whose populated
  share departs from the month's new-method share. Two of the three population patterns
  did exactly that, so the test demonstrably fails when the data warrant it.
- The Dutch backward test, as rebuilt. Overturned by any field attributed to the event
  whose population history dates it elsewhere, or by any column moving materially at an
  undocumented month. Seven fields and four movements did, so the test fails and the
  claim it was written to support is withdrawn.
- The forward structural-zero screen. Overturned by any pre-event population in a
  demonstration field. BAGPandIDs failed it, which is why it is excluded.
- The Freddie cross-vintage identity. Overturned by more than one distinct first
  populated month across the 15 pre-horizon vintages. There is one.
- The witness batteries. Overturned by a witness moving as much as the manufactured
  jump. In the mortgage register the witness moves 1.03 pp against 0.23 pp, which is
  reported as a limitation of that leg rather than suppressed.
- The forecasting grid. Overturned by cuts in which the naive reset does no harm. Six
  of the 24 cuts are negative or within one percentage point of zero, five of them
  negative, and all are reported.

Two things are NOT falsifiable by the pipeline and are labelled as such rather than
presented as evidence. The four-register reporting_only classification is a hand-coded
list of documentary judgements; the discipline bit, since it removed two Freddie fields
including the antecedent's exemplar, but it cannot be contradicted by the data. And the
permutation p is degenerate for three of the four monthly demonstration series: the
supremum of the permutation distribution is attained by the sorted arrangement, and
the observed series attains it exactly for the certificate register (7,405.9 on the
Y-share column, 15,372.5 on the populated-share column), the French register
(148,628.1) and the Dutch register (71,311.6), so p = 1/(1+B) is forced. The mortgage
register is the exception, where the observed 146.6 sits below the sorted series' 228.7.
The permutation p is therefore retained only as a labelled floor for one register and
carries no weight of evidence anywhere; the evidence is the documented chronology, the
structural zero and the magnitude in residual standard deviations.

---

## v2 adjudication (2026-08-06) and the certified claim set

The protocol v2 adversarial adjudication (`attacks/ATTACK-REGISTER-V2.md`, run record
`attacks/V2-RUN.md`, results object `results/v2_results.json`) pruned this paper's
record to twelve registered claims and attacked each once under two-sided synthetic
controls. Where this file and the v2 record disagree, the v2 record governs. The
manuscript asserts only the certified set below.

Verdicts, mechanical: C1 SURVIVES, C2 SURVIVES, C3 WEAKENED, C4 OVERTURNED,
C5 OVERTURNED, C6 INADMISSIBLE (untestable), C7 SURVIVES, C8 SURVIVES (null),
C9 WEAKENED, C10 OVERTURNED, C11 OVERTURNED, C12 OVERTURNED. Under the register's
paper-level rules the supporting census (C4, C5, C11, C12) is withdrawn, C10's
chronology-as-citable-appendix is withdrawn, and the paper stands on the certified
set:

1. Certificate register demonstration (A1): D1 +71.21 pp at 2014-12 on mains_gas_flag
   (Y-share), witness (mains gas in mainheat_description) -1.89 pp, gap G 69.32 pp;
   window 36 months either side, pre segment 35 months (extract begins 2012-01).
2. French register demonstration (A1): D1 +97.86 pp at 2021-07 on
   surface_habitable_logement pooled by exact name over the three published
   generations, witness (floor area under either generation's name) -1.51 pp,
   G 96.35 pp.
3. Dutch register demonstration (A1): D1 +99.34 pp at 2021-01 on Energiebehoefte,
   witness (Energieklasse populated share) -1.33 pp, G 98.01 pp. All three A1 field
   values reproduce the paper's pipeline to two decimal places from an independent
   rebuild of the population histories (certificate 71.2102, French 97.8606, Dutch
   99.3376; witnesses -1.8915, -1.5133, -1.3312).
4. Backfill horizon (A2): all 107 quarterly vintages enumerated from the directory
   listing and streamed in full (2.8 billion loan-months, 40.2 GB zipped); every one
   of the 60 vintages originated 1999Q1 to 2013Q4 first populates
   borrower_assistance_status_code in exactly 2014-01, at loan ages 3 to 180 months;
   n_distinct = 1, slope b = 0.00 months per origination year. Over all 107 vintages:
   48 distinct first months, b = 4.93 (95 per cent interval 4.37 to 5.48). The
   2014-01 onset is the calendar backfill horizon of the September 2020 disclosure
   (Release 25), not cohort seasoning. Reader validation: pandas and pyarrow readers
   agree exactly on vintage 2000Q1 (3,831,867 loan-months).
5. Dating (A3, WEAKENED to m = 2): under three dating rules (first month at or above
   1 per cent; largest month-on-month change; argmax of single-shift sup-F at 15 per
   cent trimming) applied to programmatically enumerated candidates (93 certificate
   columns with 4 event-attributed fields tested, 21/6 mortgage, 217/1 French, 40/10
   Dutch), the French and Dutch registers pass (all rules date 2021-07 and 2021-01)
   and the certificate and mortgage-performance registers fail. Certificate:
   mains_gas_flag and photo_supply dated 2014-12 by all three rules; uprn and
   uprn_source dated 2012-01, 2012-03 and 2018-07 against the documented 2021-11
   addition. Mortgage: all six tested fields fail, borrower_assistance_status_code
   dated 2020-04 by all three rules (the COVID forbearance surge, five months before
   the September 2020 release), estimated_loan_to_value dated 2017-04 against the
   October 2018 release, zero_balance_removal_upb dated 1999-01/1999-02/2021-09
   against April 2020, current_month_modification_cost dated 2010-07/2020-07/2010-11
   against July 2021, payment_deferral_flag dated 2020-10/2020-07/2020-10 against
   September 2020. Certified statement, least favourable attribution: population
   history alone misdates the documented event in at least two of the four registers
   with monthly pre-event history; under the inclusive attribution (retired fields
   charged to the event) no register passes (m = 0). The two failing registers are
   the two whose events are backfilled. HMDA is scored no_power (two annual points).
6. Degeneracy (A7): r = F_observed / F_sorted = 1.000000 exactly for the three
   step-from-zero series (certificate sup-F 8,102.0 on 174 months, 2012-01 to
   2026-06; French 262,398.6 on 229 months, 2006-01 to 2026-08; Dutch 71,311.5 on
   120 months, 2016-07 to 2026-06), so the observed arrangement attains the
   permutation supremum and the permutation p is forced to 1/(1+B); the
   mortgage-performance series gives r = 0.6455 (144.9 against 224.6 on 316 months,
   1999-06 to 2025-09), so the ratio is not an identity of the code. No break-test
   inference is offered anywhere in the paper.
7. Forecasting null (A8): rebuilt under the paper's own 15 per cent trimming rule the
   monitor first admits the reset at origin 2016-06 (argmax at all 43 remaining
   origins of 71 scanned); over 70 one-step forecasts (evaluation 2014-02 to
   2019-12, estimation start 2011-01) the naive pipeline's RMSFE is 10.58 per cent
   higher (0.02879 against 0.02604), MAFE 4.29 per cent higher, DM 1.1945 with
   Newey-West lag 4, below 1.645; stationary bootstrap (block 6, 10,000 draws,
   SEED 0) puts the minimum detectable effect at 80 per cent power at MDE_pc 14.78
   per cent, inside the 25 per cent informativeness band. Both attack branches
   exercised: adding 0.006 to the naive absolute error lifts DM to 2.6953; identical
   pipelines give a zero differential.
8. HMDA schema census (A9, WEAKENED): new names 88 (rule N-a, raw headers), 74 (N-b,
   slug), 68 (N-c, slug with derived_-prefixed and _name-suffixed columns dropped
   from both years); disappearing names 67/53/35; schema sizes 78 (2017 header) and
   99 (2018); n_new_min = 68, winning rule N-c. The earlier claim of at least 80 is
   not supported; the certified statement is at least 68 under every normalisation.
9. Dutch movement census (A6's computed fact, claim C6 untestable): 23 movements of
   5 pp or more across the 42 columns by single-shift sup-F; every one lies within
   one month of the register's single chronology entry (the 2021-01 NTA 8800
   switch); the undocumented movement set is empty, so the stamp-resolution claim C6
   could not separate its controls (smallest attainable chance p 0.19 on a
   one-element set) and is reported as untestable, not as supported.
10. Union pooling (A11's computed parts, claim C11 OVERTURNED): the union-of-names
    series moves -1.51 pp at 2021-07 (pre mean 100.00, post 98.48), so the
    manufactured shift is a property of the exact-name pooling rule; but the
    same-construct validation fails, rel_med 0.305 attained in 2021-08 (median old
    53.65 m2 on 4,142 values against new 70.0 m2 on 81,147; other transition months
    0.063, 0.147, 0.132) against a 0.15 threshold, so the union is NOT validated as
    a repair and construct agreement outside the transition months cannot be bounded
    by this design.

Overturned supporting numbers, recorded so the withdrawals are auditable: C4 silent
births k = 2 of 5 candidates surviving the composition control inside the modal
type_batiment (appartement) over 215 queryable fields screened
(facteur_couverture_solaire_n1, cop_generateur_n1_ecs_n1); C5 EnergieIndex populated
on 49.16 per cent of 2,697,082 old-method certificates and 0.00 per cent of
3,488,611 new-method ones, Energieklasse on 98.31 per cent of new-method ones, so
the registered completeness claim fails on its old-method branch; C10 q = 9 of 9
chronology rows without verbatim quote or document date and d = 2 registers with
contradictory workspace dates; C12 derived lifecycle set of 27 against a coded set
of 5, symmetric difference j = 24.

Event-date sourcing (closes the C10 production condition for the manuscript): every
event date the manuscript asserts is cited inline to a primary release document in
its Section 2.2. Verbatim quotes are carried for the UPRN addition (MHCLG change
log, November 2021 entry, retrieved 2026-08-12), the Regulation C effective date
("This rule is effective on January 1, 2018", 80 FR 66128), the arrete's entry into
force ("Entree en vigueur: 1er juillet 2021", Legifrance) and the NTA 8800 switch
("Per 1 januari 2021 is de NTA 8800 van kracht", RVO). The Freddie release entries
are cited to the Release Notes document (retrieved and parsed at reference
verification; the host rejects plain programmatic fetches, so no verbatim quote is
reproduced). The one event without a retrieved primary release document at all,
neither to a day nor to a month, is the certificate go-live: the day (8 December
2014) rests on a dated secondary practitioner notice and the month (2014-12) on
the register's own population history under all three dating rules. Section 2.2
of the manuscript, and the caption of Table 1, both say so in terms. The UPRN contradiction
(November 2020 in SPEC.md and STAGE0.md against November 2021) is resolved: the
primary source states November 2021, and both planning records now carry dated
corrections.
