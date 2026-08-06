# UK-40 protocol-v2 attack run

ANALYST record. Register: `attacks/ATTACK-REGISTER-V2.md`, registered 2026-08-06
and not edited by this run. Code: `code/v2/`. Machine-readable output:
`results/v2_results.json`. Run 2026-08-06, SEED = 0, shared venv, deterministic.

No falsification condition, window, threshold or statistic in the register was
altered. Where an attack could not be implemented exactly as written, the
deviation is recorded in section 5 with the closest faithful version.

---

## 1. Headline

Six attacks registered. **Three admissible, three inadmissible.** The
admissibility gate is two-sided: the claim-false control must return OVERTURNED
and the claim-true control must return SURVIVES, both through the same code path
as the real application. Three attacks failed it. Their results on the real data
are not reported and their claims are not adjudicated.

| attack | claim | control-false | control-true | admissible | verdict |
|---|---|---|---|---|---|
| ATT-1 | K2 bounded null | SURVIVES | SURVIVES | no | INADMISSIBLE |
| ATT-2 | K3 within-geography | OVERTURNED | SURVIVES | yes | **SURVIVES** |
| ATT-3 | K4 one event | OVERTURNED | SURVIVES | yes | **SURVIVES** |
| ATT-4 | K5 attritional | OVERTURNED | WEAKENED | no | INADMISSIBLE |
| ATT-5 | K6 regime marker | OVERTURNED | OVERTURNED | no | INADMISSIBLE |
| ATT-6 | K1 code exhaustive | OVERTURNED | SURVIVES | yes | **SURVIVES** |

The estimator, the >= 20-contract floor and the tract-cluster bootstrap
(B = 500, `default_rng(0)`) are imported unchanged from `code/g2lib.py`. The v2
panel store reproduces the reported baseline exactly: AUC(RR2.0) 0.8046,
AUC(legacy) 0.7884, delta 0.0161, interval [-0.0066, +0.0392], se 0.0117.

---

## 2. The three admissible attacks

### ATT-2, for K3. Partition attack. SURVIVES.

Levels enumerated from the panel's own key columns, never listed by hand:
state, county (`censusGeoid` characters 1 to 5), tract. Units qualify at
>= 20 legacy and >= 20 RR2.0 claims.

| level | qualifying units | Dbar (exposure-weighted) | units with D > +0.010 | pooled D |
|---|---:|---:|---:|---:|
| state | 4 | -0.0275 | 0 | +0.0163 |
| county | 10 | -0.0489 | 4 | -0.0026 |
| tract | 13 | 0.0000 | 0 | +0.0193 |

All six states individually, with per-state tract-cluster bootstrap intervals:

| state | D | 95 per cent interval | claims RR2.0 / legacy |
|---|---:|---|---:|
| FL | -0.0082 | [-0.0345, +0.0155] | 48,338 / 1,682 |
| NC | -0.0331 | [-0.2405, +0.0708] | 320 / 30 |
| SC | -0.0003 | [-0.0766, +0.0635] | 1,171 / 56 |
| TX | -0.0627 | [-0.1452, +0.0175] | 458 / 66 |
| MS | not estimable | below 20 legacy claims | |
| PR | not estimable | below 20 legacy claims | |

Registered condition: OVERTURNED if county Dbar > +0.010 or two or more states
exceed +0.010; SURVIVES if Dbar <= 0.000 at state and county level and at most
one state exceeds. County Dbar -0.0489, state Dbar -0.0275, states exceeding 0.
**SURVIVES.**

Two things K3 must now say. First, **only four of the six states are
estimable**: Mississippi and Puerto Rico fall below the 20-legacy-claim floor
and are reported as not estimable, not pooled. The claim "negative in every one
of the six sampled states" is not supported and must become "negative in all
four estimable states, two not estimable". Second, **the pooled positive
persists** at +0.0163 while the within-geography means are negative, which is
the Simpson result K3 asserts, but the county level is heterogeneous: four of
ten qualifying counties carry D > +0.010 on 31.5 per cent of qualifying
exposure.

Controls. Claim-false, per-state rank boost solved by bisection to D = +0.040
per state: state Dbar +0.0397, four states exceeding, OVERTURNED. Claim-true,
per-state boost to D = -0.020 with cross-state composition untouched: state
Dbar -0.0201, county Dbar -0.0379, zero states exceeding, pooled D still
positive at +0.0067, SURVIVES.

### ATT-3, for K4. Population versus skill. SURVIVES.

`I` is the 1,508 tracts carrying at least one Ian claim, 2,837 cells.

| cut | AUC RR2.0 | AUC legacy | claims RR2.0 / legacy |
|---|---:|---:|---:|
| (a) all claims in tracts outside I | 0.6475 | 0.7036 | 1,412 / 157 |
| (b) non-Ian claims inside I | **0.5262** | 0.4634 | 2,136 / 94 |
| (c) non-Ian claims everywhere | 0.6495 | 0.6387 | 3,548 / 251 |

Registered condition: OVERTURNED if AUC(RR2.0) on cut (b) >= 0.750; SURVIVES if
<= 0.680. Observed 0.5262. **SURVIVES.** Inside the geography Ian struck, the
RR2.0 price ranks the non-Ian losses of that same geography at essentially
chance. The collapse is a loss of skill, not a change of population.

Controls. Claim-false, score replaced by the realised non-Ian rate: cut (b)
0.9221, OVERTURNED. Claim-true, score replaced by the realised Ian rate with
zero-Ian ties randomised at `default_rng(0)`: cut (b) 0.6786, SURVIVES. The
claim-true control clears the 0.680 threshold by 0.0014, which the register
itself flagged as the closest pair in the set. It passed as written and was not
adjusted.

### ATT-6, for K1. Code exhaustiveness. SURVIVES.

Eighteen distinct `rateMethod` values read from the pulled six-state policy
rows. `RE` first reaches 1,000 rows in a month in **2021-10**, the published
new-business start, and holds 99.788 per cent of the 2023 effective cohort and
99.200 per cent of the 2024 cohort. No value first appears on or after 2021-10
holding >= 0.5 per cent of the 2023 cohort, so no candidate unmarked RR2.0 code
is flagged. No documented legacy value other than `G` holds >= 1.0 per cent of
the 2024 cohort, so no surviving-legacy anomaly is flagged. The 2022 effective
cohort is 2,117,695 policies; RR2.0 counts 1,787,369 under `{RE}` and 1,787,369
under `{RE} union {candidates}`, a difference of **0.0000 per cent**.
**SURVIVES.**

Worth recording for the manuscript, not a flag: `G` first reaches 1,000 rows in
2022-11 and holds 0.799 per cent of the 2024 effective cohort with 1,384 claim
rows. It is below the registered 1.0 per cent threshold and is excluded by name
from the anomaly rule, but it is the only legacy-listed code with a material
post-reform presence.

Controls. Claim-false, 5 per cent of `RE` relabelled to a fabricated code `Z9`
with post-2021-10 effective months: `Z9` flagged, cohort difference 4.2069 per
cent, OVERTURNED. Claim-true, 5 per cent relabelled to legacy code `1` with
code-1 effective months: nothing flagged, difference 0.0000 per cent, SURVIVES.

---

## 3. The three inadmissible attacks

### ATT-1, for K2. INADMISSIBLE. Claim-false control returned SURVIVES.

The claim-false construction is a 5 per cent seeded tract subsample, meant to
embody "the design has no power". It does not. On that subsample the panel's own
baseline delta is **+0.0935** with bootstrap se 0.0365, so the interval excludes
zero at every registered target, including D* = 0.10 where it runs
[+0.0162, +0.1573]. The construction that was supposed to destroy power instead
produced a panel with a large positive point estimate and adequate separation.

A second defect surfaced inside it. The registered blend
`s(lambda) = quantile_transform((1 - lambda) rank(s) + lambda rank(y/X))` with
`lambda` in [0, 1] can only move delta-AUC upwards from the panel's own
baseline, so on this subsample the targets D* = 0.033 and D* = 0.05 are
unreachable and the bisection returns `lambda = 0` for both. The injection
family is one-sided.

For completeness the claim-true control (ten-times-resampled panel) returned
SURVIVES as required. Two SURVIVES verdicts means the test does not
discriminate. K2's power sentence is **not adjudicated** and, under protocol v2
section 2, the confound is an untested limitation.

### ATT-4, for K5. INADMISSIBLE. Claim-true control returned WEAKENED.

Claim-true replaces the score by the realised clustered claim rate, which is
supposed to carry no diffuse information. Diffuse AUC by loss year under that
control: 0.5369 (2022), 0.4245 (2023), **0.6721 (2024)**, 0.5597 (2025). The
registered SURVIVES band requires <= 0.660 in all four years, so 2024 puts the
control at WEAKENED. Clustered and diffuse claim rates are correlated across
cells because both load on the same exposure, so the SURVIVES side of the band
is not reachable even when the claim is true by construction.

Claim-false (score replaced by the realised diffuse rate) returned OVERTURNED at
0.9348, 0.9587, 0.9299 and 0.9588, so the failing direction works and the
surviving direction does not. K5 is **not adjudicated**.

Step 1 of the registered computation is a data diagnostic, not a verdict, and it
ran: the share of claims with a null `floodEvent` is 0.0391 in loss year 2022,
0.1794 in 2023, 0.0210 in 2024 and 0.6830 in 2025, and the largest
month-on-month change in that share is **0.9779**, at 2023-08. The event label
is applied late and moves by almost its whole range in a single month. That
supports the confound ATT-4 was written to test; it does not adjudicate K5.

### ATT-5, for K6. INADMISSIBLE. Claim-true control returned OVERTURNED.

The supplementary pull ran as registered: `api/open/v3/NfipClaims`, six states,
loss years 2015 to 2021, four fields, **248,494 rows**, 43 pages, 11,292,569 raw
bytes, cached with sha256 sidecars and appended to `data/raw/MANIFEST.md`.

The claim-true control is "overwrite `rateMethod` with `RE` independently at a
probability equal to the in-force RR2.0 exposure share of the claim's own loss
month". That share is **0.000000 in every month before 2021-10**, computed from
the pulled policy book by the same day-count construction as `03_g1_panel.py`.
The control therefore overwrites nothing on the window the statistic is computed
over: it is a no-op, and it returns whatever the real data returns. It returned
OVERTURNED. A control whose verdict is a function of the real result is not a
control, and the attack fails the gate.

K6 is **not adjudicated**. See section 4 for what the no-op control disclosed.

Claim-false (RE assigned at 0.82 irrespective of loss date) returned OVERTURNED
at 90.40 per cent, as required.

---

## 4. Disclosures: numbers the run produced that are not verdicts

Recorded in `results/v2_results.json` under `disclosures`. None of these
adjudicates a claim. They are reported because each was produced by an attack's
own machinery and suppressing them would be selection in the paper's favour.

**D1. The claims-side regime marker is not an in-force attribute.** Because
ATT-5's claim-true control is a no-op on the pre-reform window, the number it
printed is the real one. Of 247,935 six-state claim rows with `dateOfLoss`
before 2021-10-01, **115,798 carry `rateMethod` = `RE`**: 46.71 per cent of all
pre-reform rows and 46.71 per cent of regime-coded pre-reform rows. The earliest
`RE`-coded loss date is **2015-01-03**. The share rises monotonically with loss
year: 27.26 (2015), 33.65 (2016), 47.86 (2017), 51.68 (2018), 51.87 (2019),
66.00 (2020), 68.72 (2021), and runs 34.87 (PR) to 55.33 (MS) by state. No
Risk Rating 2.0 policy existed on any of those dates. This was verified by an
independent recomputation from the raw parquet outside the attack code.

The implication is for the DESIGNER and the ADJUDICATOR, not for this record:
if the field is refreshed to the policy's current rating method, then the
claims-side exposure-share against claims-share divergence behind K6 is at least
partly a register refresh, and the regime attribution behind K2 to K5 is
affected at the definition step. **No verdict is recorded on K6, and none of the
admissible verdicts in section 2 is revised here.** The register's own remedy is
an amended CONTROL-TRUE that strips the marker before assigning it; a
strip-and-assign variant was run as a declared diagnostic and returned 0.0000
per cent, that is SURVIVES, but it is not the registered control and is not used
to adjudicate anything.

**D2. The tract level of the ATT-2 partition space is mechanical.** Every
(tract, regime) key in the W1 panel holds exactly one cell (maximum 1, share
1.0000), so the within-arm score is constant, the weighted AUC is 0.5 in both
arms and D is 0.0000 by construction. The tract row of the ATT-2 table is not
evidence. The registered falsification condition uses only the state and county
levels, so the ATT-2 verdict is unaffected.

**D3. The ATT-1 injection family is one-sided.** Recorded in section 3.

---

## 5. Deviations from the register

1. **ATT-5 pull, transient shedding.** The OpenFEMA CSV endpoint returned HTTP
   200 with an empty body for several state-by-year windows on 2026-08-06 while
   the same filters served correctly minutes later. Empty bodies are never
   cached; the pull retries and re-attempts shed windows on later passes. All 42
   windows completed. No window was dropped and no filter was changed.
2. **ATT-5 field count.** The register specifies four fields. The state label is
   taken from the window filter rather than added to `$select`, so the payload
   stays at exactly the four registered fields.
3. **ATT-6 enumeration window.** The register asks for counts by effective month
   from 2015-01 to 2025-12. The pulled policy rows exist only for effective
   months from 2021-01 (all six states) and from 2023-01 the core states only,
   so months before 2021-01 are empty and the 2024 effective cohort is FL, NC and
   SC. The registered test is still executable as written because 2021-01 to
   2021-09 lies inside the pull, so a first appearance on or after 2021-10 is
   distinguishable from a pre-reform one. Nothing was substituted.
4. **ATT-5 claim-true control, literal implementation.** "Overwrite with `RE` at
   probability p" was implemented literally: rows not drawn keep their original
   value. This is what decides admissibility. A strip-and-assign variant, in
   which rows not drawn are assigned a legacy code, was written into the script
   before the data were read and is reported as a diagnostic only. No threshold
   was moved and no control was repaired.
5. **Bisection tolerance.** ATT-1 and ATT-2 solve `lambda` by bisection to the
   registered tolerance of 0.002 over 60 iterations. Where a target is
   unreachable within the registered family the solver returns the nearer
   endpoint and flags `solved = false`; both such cases are reported in section 3
   rather than being silently rounded.

---

## 6. Files

- `code/v2/v2lib.py` shared helpers; estimator and bootstrap imported from
  `code/g2lib.py` unchanged.
- `code/v2/00_att5_pull.py` supplementary OpenFEMA pull.
- `code/v2/att1.py` to `code/v2/att6.py` one file per registered attack, each
  running both controls before the real data.
- `code/v2/run_all.py` runner, writes `results/v2_results.json`.
- `code/v2/07_disclosures.py` computes the section 4 disclosures and patches the
  results object.
- `data/processed/v2/att5_claims_2015_2021.parquet` the supplementary pull.
