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
so the fifth register is computed under identical rules).
Machine-readable outputs: `results/freddie_field_matrix.json`,
`results/freddie_monthly.json`, `results/epc_field_matrix.json`, `results/hmda_field_matrix.json`,
`results/dpe_field_matrix.json`, `results/headline.json`, `results/attack.json`,
`results/schema_chronology.json`, `results/robustness_sc.json`,
`results/nl_ep_online_field_matrix.json`, `results/nl_ep_online_field_matrix_monthly.json`,
`results/nl_break_battery.json`; the refreshed cross-register table in
`data/processed/table1_field_birthdays.csv` (13 rows).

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

| register | demo field | documented event | detected break | manufactured jump | perm p |
|---|---|---|---|---:|---:|
| Freddie SFLLD | borrower_assistance_status_code | Release 25 backfill horizon 2014-01 | 2014-02 (local sup-F 760.5); a strong SECONDARY break, dominant break is 2020 COVID | +0.23 pp from exact zero | 0.0001 |
| HMDA LAR (DC) | applicant_age_above_62 | Reg C 2015 rule, effective 2018-01-01 | 2018 (two-point discontinuity) | +15.25 pp [Wilson 95: 14.86, 15.65] | n/a |
| UK EPC | mains_gas_flag | RdSAP 9.92 go-live 2014-12-08 | 2014-12 exactly, dominant break (all detectors) | +71.21 pp | 0.0001 |
| France DPE | surface_habitable_logement | re-versioning 2021-07-01 | 2021-07 exactly, dominant break (all detectors) | +97.86 pp | 0.0001 |
| NL EP-Online | Energiebehoefte | NTA 8800 mandatory from 2021-01-01 | 2021-01 exactly, dominant break (all detectors) | +77.73 pp | 0.0001 |

In all five registers the naive series breaks at the documented schema event and nowhere
nearby. In three of the four monthly registers the event break is the DOMINANT break in the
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
  other half of the same event and is the paper's only field DEATH, falling from 49.13 per
  cent before to 0.04 per cent after.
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
  3,717 of them under NTA 8800 and 1,065 under the older methods. If the born fields were
  recording a phenomenon that appeared on 1 January 2021, both families would carry it. If
  the birth is reporting-only, the field's populated share must equal that month's NTA 8800
  share exactly. It does, to an absolute difference of 0.000016 of a percentage point in
  the event month, and the identity holds in all 120 months with a maximum absolute
  deviation of 0.0000 percentage points across every one of the ten born fields. The
  population of these fields is a deterministic function of the calculation method, not of
  the calendar and not of the dwelling, which is what reporting_only means. That is a
  stronger warrant than any of the other four rows carry, and it is worth saying plainly
  that the other four rest on documentation because their registers do not stamp the
  instrument on the record.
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
- undocumented (measured, not classified): EPC tenure (a 26 to 100 per cent ramp,
  2012-2015) and six silent births inside the NEW DPE register (below).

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

Verdict on the named statistic: SURVIVES both attacks unchanged (all five pre-named
demonstrations are clean and unbackfilled). Verdict on the paper's census around it:
WEAKENED, in two specific ways that the abstract must carry: (i) two of the four
Freddie instrument births, including the UK-M4 exemplar, are phenomenon-linked and leave
the clean set; (ii) population history alone cannot date schema events in three of five
registers (backfill in both directions: partial backfill manufactures false birthdays,
full backfill erases true ones), so the audit tool is redefined as a join of population
histories to release documentation. The third weakening carried by earlier versions of
this file, that the NL register was data-unverified so the cross-country claim was three
countries and not four, is retired: the Dutch arm is computed and the reach is four
countries across five registers. Overall G2 outcome recorded in `results/attack.json`:
WEAKENED, on the two surviving grounds.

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
a UPRN although the field entered the extract in November 2021 (assessors began populating
UPRNs from AddressBase in September 2020, an earlier and distinct fact; the backfill point
is unchanged - the field entered the published extract years after the 2012 lodgements it
now carries).

## Finding 4 - explicit versioning helps at the seam and fails inside the version (RQ3)

The DPE re-versioning is total: 22 fields become 230 (219 queryable by the _exists_
endpoint, 11 description fields rejected by the API and recorded as such), with 7 names
surviving of which 4 are platform housekeeping and only 3 substantive. The register
declares the seam in its own dataset titles, which is the best disclosure design in the
set, and the demonstration break is still manufactured the moment a user pools by exact
field name across generations, which published DPE splices do. Inside the new register,
the census finds six fields born silently AFTER the 2021 re-versioning, with no schema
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

59 fields born at a stroke on 2018-01-01 under a rule adopted in October 2015 (46 code
fields in 2017, 99 in 2018, 5 deaths, 30 renames conservatively classified as
continuations so 59 is a floor). The full-field matrix shows the partial-exemption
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

The second is the strongest classification warrant in the paper, set out in the attack
section above: because EP-Online stamps the calculation method on every certificate and the
transition month carries both method families, the reporting-only classification is tested
rather than adjudicated. The born fields' populated share equals the month's NTA 8800 share
in all 120 months, maximum absolute deviation 0.0000 percentage points.

The third is a register-design observation that generalises. NTA 8800 is re-released
annually, and the register records the release on every certificate. That is good practice:
the instrument change is visible in the data rather than having to be reconstructed from
release notes, which is exactly what breaks population-history dating in the EPC, DPE and
Freddie registers. The lesson for register operators is narrow and cheap: stamp the
instrument version on the record, and a field-birthday audit becomes a join rather than an
inference.

Two limits on the Dutch arm, stated as limits. The register carries one documented schema
event and not a sequence, so it supplies a demonstration and a classification test but no
chronology of its own and no independent forecasting exhibit. And the complete file is a
current-label snapshot: superseded certificates are purged, so a pre-event month contains
only the certificates still current at 1 July 2026, 393,828 in 2020-12 against 4,782 in
2021-01. That attenuates counts and is a genuine threat to any count-based series, which is
why no count-based series is used here; a within-month populated share cannot be
manufactured by survivorship, because survivorship cannot populate a field belonging to a
method that did not yet exist.

## Finding 6 (forecasting) - the artefact corrupts a real-time forecast

Computed by `code/09_forecasting_demo.py` (SEED=0), output in `results/forecasting_demo.json`,
figure in `figures/fig_forecasting_demo.png`.

Target: the Freddie D90+ serious-delinquency share (loan-months 90 or more days past due
over all loan-months), a genuine forecastable distress series, not the degenerate born
field. The model is a direct h-step OLS AR(p) with an intercept, lag order chosen by AIC
over {1,2,3,4} at each origin in real time, expanding window, evaluated over target dates
2014-02 to 2019-12 (pre-COVID, so the genuine 2020 break is excluded from the evaluation).
The analyst monitors the naive borrower-assistance share (the born field) for breaks. A
real-time sup-F on that predictor puts its largest break at 2014-01/02 at every origin from
2014 to 2019 (F from 1,293 to 5,249; the genuine 2020 COVID surge is not yet observed), so
a real-time analyst reacts to the 2014-02 artefact. Two pipelines differ in one thing: the
schema-naive analyst applies a textbook Pesaran-Timmermann estimation-window reset,
discarding pre-2014-02 history, while the schema-aware analyst, told by the field-birthday
audit that 2014-02 is a 2020 backfill artefact, does not reset.

With a post-crisis estimation start (2011-01), where the discarded history is the same calm
regime as the forecast period, the spurious reset raises one-step RMSFE by 17.4 per cent
(0.0264 aware to 0.0310 naive, n=64) and MAFE by 8.5 per cent (Diebold-Mariano 1.58,
one-sided p about 0.06). The loss is largest immediately after the reset (2014-15 RMSE ratio
1.28) and decays but never closes. It is robust to horizon (h=3: +14.7 per cent) and to
start (2012-01, h=1: +17.5 per cent; 2012-01, h=3: +22.9 per cent). Reported honestly: a
plain AR(1) reset is roughly neutral (persistence forgives the data loss), and a
crisis-spanning estimation window can reverse the sign (dropping 2008-10 crisis data
genuinely aids long-horizon forecasts, disclosed as a confound: 2008 start, h=6, RMSE ratio
0.48), so the danger is specific to two conditions, both met here: an artefact break that
dominates the monitored predictor in real time before any genuine later break, and a target
whose discarded history is same-regime. This is the International-Journal-of-Forecasting
anchor: the field-birthday artefact is not only a detection curiosity but a measured
out-of-sample forecast cost.

## Table 1

`data/processed/table1_field_birthdays.csv` now carries 12 rows: register, documented
schema event with citation anchor, computed population birth, attack-1 classification,
attack-2 backfill verdict, and the manufactured jump where the row is a clean
demonstration. The chronology with full citations and quotes is
`results/schema_chronology.json`.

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
  leaves all five at the floor); the census battery around them reports F statistics, not
  p-based counts.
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
