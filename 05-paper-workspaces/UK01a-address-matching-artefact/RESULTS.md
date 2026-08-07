# UK-1a, RESULTS (Rev 2, post-red-team)

**Paper:** *The registered-office artefact: how a firm-to-premises address join inverts effect estimates* (methods paper; energy application is the demonstration)
**Stage gate:** G3 → **Rev 2** (post-red-team) · run 2026-07-18 · every number below was computed on this machine by the command shown.

> **v2 adjudication, 2026-08-07.** Independent recomputation (`attacks/V2-ADJUDICATION.md`)
> reproduced every value in this file that it rebuilt, to the printed digits. Three claims
> below are **withdrawn** and are retained only as history; each is marked WITHDRAWN in
> place. They are:
> (a) the three-address decomposition (M4x1), withdrawn because the candidate list was
> hand-selected on the outcome and on the coefficient it was used to move (protocol v2
> rule 1). Its replacement is the leave-self-out screen recorded in §4.3a below;
> (b) "the M6 null points away from an energy-operating-cost channel" (§4.5), withdrawn
> because the null is underpowered: the minimum detectable band F by intensity interaction
> is 1.633;
> (c) the certified institutional label on the IP-signature addresses and the temporal
> direction of address migration, both **untested** rather than false. The label rests on
> statute and guidance, not on any measurement in this workspace, and one register snapshot
> carries no address history.
> Two arithmetic corrections. §4.1 band A rate is 0.705%, not 0.706% (20 of 2,835 = 0.7055).
> And the event-matched placebo at k = 6 is a range over twenty draws, 2.77384 to 2.78880
> (`results/v2_a3.json`), so it must be reported as "between 2.774 and 2.789", never as the
> single value 2.789, which is the maximum draw. §4.3a states the range correctly; the Rev 2
> summary quoted below predates the correction and is retained as history.

Environment: `.venv` (Python 3.13.11), `requirements.txt` pinned.
Full pipeline:

```bash
.venv/bin/python code/01_parse_epc.py      # EPC register -> parquet          (~22 s)
.venv/bin/python code/02_match.py          # reg-office concentration + match (~1 m 48 s)
.venv/bin/python code/03_analysis.py       # linkage, descriptives, models    (~7 m)
.venv/bin/python code/04_figures.py        # Figures 1-5                      (~28 s)
```

Machine-readable outputs (every figure in this document is drawn from them):
`data/processed/01_epc_stats.json`, `02_match_stats.json`, `03_analysis_stats.json`.

> **Rev 2 (post-red-team), what changed and what survived.** Three G5 referees
> and the supervisor (ADJUDICATIONS §A13) reproduced the sign reversal exactly;
> it is real. But three findings changed the paper materially and are now
> implemented in the pipeline:
> 1. **Inference.** The EPC band is assigned at the *premises* level and
>    thousands of firms share one premises, so iid standard errors are wrong by
>    construction, the exact error the paper is about. **Every logit now carries
>    cluster-robust standard errors** at the premises and registered-address
>    level. Under clustering the naive model's headline collapses (**M4 band A:
>    p ≈ 1e-77 → p = 0.080**) while the filtered model **M1 survives** (band F
>    p = 3.4e-4, band A p = 5.5e-3). The iid "p < 10⁻⁷⁷" was an artefact.
> 2. **Mechanism.** The Rev 1 story ("agent offices are well-rated A/B buildings
>    full of high-insolvency shells") is **falsified** and withdrawn. The event
>    rate by registered-office concentration is a **non-monotone inverted U**
>    (0.86 / 0.92 / 1.33 / 1.79 / **4.95** / **0.25** % for 1 / 2 to 5 / 6 to 20 /
>    21 to 100 / 101 to 1000 / 1001+ firms per address), driven by **insolvency
>    practitioners' offices** in the 101 to 1000 band: a failed firm's registered
>    office is migrated to its liquidator on appointment, so the address is
>    insolvent *by construction of the field*. **74.1%** of unfiltered events sit
>    at majority-insolvent addresses. A **leave-self-out screen** defined only on
>    a firm's co-registrants moves M4 band A from **2.518 → 0.703**, where an
>    event-matched removal of the same 8,881 firms and 7,760 events from
>    unflagged addresses moves it to **2.789** (§4.3a). The A/B tilt of agent
>    buildings is a mere **3.4 pp**, far too weak to reverse a sign.
>    *(v2: the "insolvency practitioners' offices" label and the temporal
>    direction of migration are **untested**, not certified; the three-address
>    decomposition that stood here is **withdrawn**. See the banner above.)*
> 3. **Selection & disclosure.** Listwise deletion on missing SIC was selection
>    on the outcome (dropped 201 of 1,332 primary events, 199 in liquidation);
>    missing SIC is now an **explicit category** and the events are retained.
>    Band G's erratic converged path (**0.83 → 3.32**, p = 6e-27 across the
>    threshold) is now reported, not concealed.
>
> **Headline (corrected).** The EPC x Companies House join is dominated by a
> measurement problem, not a data-availability problem. 60.54% of UK companies
> register at an address shared with ≥1 other company, and one address hosts
> **75,522** of them. Matching EPC premises to registered offices without a
> concentration screen **inverts** the efficiency-distress gradient, but the
> inversion is produced by mid-tail addresses whose other residents are already
> insolvent, *not* by the mega-agents the title's number names, which have the
> **lowest** event rate and barely enter the estimate. (v2: the institutional
> label on those addresses, and the direction of migration, are untested.) With
> a ≤5 screen, firms at F-rated premises show **2.03×** the odds of an open
> insolvency process relative to band C (premises-clustered 95% CI
> **1.38 to 3.00**, p = 3.4e-4), with a gradient that runs A to F at the
> endpoints. That estimate is an
> **association among survivors**, not a hazard: the register carries no
> dissolved companies, so the survival design the paper was specified around is
> **not identified** with the data in hand.

---

## 1. EPC register parsed, `code/01_parse_epc.py`

**Unit of observation (the documented rule).** A certificate is one lodged
assessment; a premises can hold many over time. The analytical unit is
**premises × certificate-date**, keyed by

```
premises_key = 'U:' + uprn                                    when a UPRN is present
             = 'A:' + norm_postcode + '|' + norm_address(address1..3)   otherwise
```

Deduplication, in order, each counted:

| Step | Rule | Rows dropped | Rows after |
|---|---|---:|---:|
|  | raw rows, `certificates-{2012..2026}.csv` |  | **1,302,387** |
| D1 | duplicate `certificate_number` → keep latest `lodgement_datetime` | **0** | 1,302,387 |
| D2 | duplicate premises × `inspection_date` → keep latest `lodgement_datetime` (collapses re-issues and clerical re-lodgements of the *same* assessment) | **67,017** | **1,235,370** |
| D3 | *nothing further collapsed*, two certificates for one premises on **different** inspection dates are two observations by design | 0 | 1,235,370 |

D1 = 0 is itself a finding: the annual files do not overlap.

**Premises-level snapshot** (latest inspection per premises): **985,276 premises**.
- 79.38% hold exactly 1 certificate; 20.62% hold ≥2; max 83; mean 1.2538.
- Premises key source: UPRN 867,996 · address 117,280.

**Real coverage over the 1,302,387 raw certificates:**

| Field | Rows | Coverage |
|---|---:|---:|
| `asset_rating_band` | 1,302,387 | **100.0000%** |
| `floor_area` (all > 0 m²) | 1,302,387 | **100.0000%** |
| `asset_rating`, `building_emissions` | 1,302,387 | 100.0000% |
| `inspection_date` | 1,302,386 | 99.9999% |
| usable postcode (BS7666-valid) | 1,302,375 | **99.9991%** |
| `uprn` | 1,176,148 | **90.3071%** |
| `primary_energy_value` | 907,890 | 69.7097% |
| street number parsed | 731,798 | 56.1892% |
| unit number parsed | 307,530 | 23.6126% |
| floor named in address | 69,103 | 5.3060% |

**Data quality.** Exactly 1 certificate carries an implausible inspection date
(`0224-02-17`, lodged 2024-02-26); flagged and nulled, not repaired.

**Band distribution, 985,276 premises:** C 326,773 · D 254,640 · B 190,063 ·
E 127,893 · A 39,643 · G 24,433 · F 19,194 · A+ 2,637.

**Floor area by band (m², median | mean)**, worse-rated premises are smaller:
A 372 | 1,777 · A+ 512 | 2,096 · B 226 | 916 · C 188 | 605 · D 176 | 497 ·
E 159 | 430 · F 160 | 424 · G 134 | 377.

---

## 2. The central identification problem, `code/02_match.py`

### 2.1 Registered-office concentration (task 3b)

Companies House publishes the **registered office**, which for a large share of
companies is an accountant's or formation agent's address, not the trading
premises. Measured over the 5,633,517 companies with a derivable address key
(of 5,734,779 on the register):

| Statistic | Value |
|---|---:|
| distinct registered addresses | **2,732,427** |
| mean companies per address | 2.0617 |
| median | 1.0 |
| 90th / 99th / 99.9th percentile | 2 / 12 / 136 |
| **maximum at one address** | **75,522** |
| addresses hosting exactly 1 company | 81.3634% |
| **companies at an address shared with ≥1 other company** | **60.5363%** |
| distinct postcodes | 978,346 |
| **maximum companies in one postcode** | **88,424** |

The asymmetry is the point: **81% of addresses host one company, but only 39%
of companies sit at such an address.**

**The tail is the agent industry** (top 6 of 25 in `02_match_stats.json`):

| Companies | Postcode | Normalised address | `CareOf` field set |
|---:|---|---|---:|
| 75,522 | WC2H 9JQ | 71 75 SHELTON ST COVENT GARDEN | 1 |
| 42,556 | EC1V 2NX | 128 CITY RD | 5 |
| 20,672 | N1 7GU | 20 WENLOCK RD | 0 |
| 19,504 | EC2A 4NE | 3RD FLOOR 86 90 PAUL ST | 4 |
| 16,952 | EC1V 2NX | 124 CITY RD | 3 |
| 16,186 | N1 7GU | 20 22 WENLOCK RD | 10 |

Two measurement findings fall out:

1. **The `CareOf` field is useless as an agent flag.** It is populated for
   0.4498% of companies, and for **1 of the 75,522** companies at Shelton
   Street. Filers instead write "C/O" into the address text, 2.7811% of
   companies, six times more, still far too few to identify agents. **Agent
   status must be inferred from concentration, not from a field.**
2. **String-level concentration understates the truth.** The same building
   appears as `71 75 SHELTON ST COVENT GARDEN` (75,522) *and*
   `71 75 SHELTON ST` (11,849). Postcode-level concentration (max 88,424 in
   WC2H 9JQ) is the better measure of true building-level hosting; the
   address-key figures below are therefore **conservative**.

**Exclusion-rule sensitivity, share of all companies at addresses hosting > N:**

| N | Addresses > N | Companies there | % of companies | % retained if dropped |
|---:|---:|---:|---:|---:|
| 1 | 509,231 | 3,410,321 | 60.5363% | 39.4637% |
| 2 | 198,196 | 2,788,251 | 49.494% | 50.506% |
| 3 | 111,771 | 2,528,976 | 44.892% | 55.108% |
| **5** | **60,181** | **2,305,206** | **40.919%** | **59.081%** |
| 10 | 31,365 | 2,092,605 | 37.146% | 62.854% |
| 25 | 14,964 | 1,831,561 | 32.512% | 67.488% |
| 50 | 8,274 | 1,594,549 | 28.305% | 71.695% |
| 100 | 4,005 | 1,294,699 | 22.982% | 77.018% |
| 250 | 1,067 | 845,996 | 15.017% | 84.983% |
| 500 | 338 | 601,440 | 10.676% | 89.324% |
| 1000 | 110 | 448,726 | 7.965% | 92.035% |

### 2.2 Match rates (task 3a)

Blocking on exact normalised postcode throughout. **UPRN cannot be used for
this join**, Companies House publishes no UPRN and no open UPRN↔company
crosswalk exists (AddressBase is licensed); UPRN serves premises identity only.

| Tier | Rule | Pairs | Distinct premises | % of 985,274 matchable | Distinct companies | % of 5,734,779 register |
|---|---|---:|---:|---:|---:|---:|
| **T1 exact** | normalised address strings identical | 485,517 | **109,183** | **11.0815%** | **485,112** | **8.4591%** |
| T2 number | same street number + ≥1 shared alphabetic token | 1,815,202 | 134,412 | 13.6421% | 868,338 | 15.1416% |
| T1 ∪ T2 |  | 2,300,719 | 224,487 | 22.7842% | 1,298,385 | 22.6405% |
| *(bound)* | premises whose postcode hosts ≥1 company |  | 846,253 | 85.8901% |  |, |

**T2 is rejected as a premises-level match, on evidence.** Two diagnostics:

- The shared-token filter removes only **0.153%** of `(postcode, street number)`
  candidates. Within a postcode the street name is near-constant, so T2 is
  effectively a postcode+number join and is described as such.
- **Of T2 pairs where both the EPC and the registered office name a floor,
  81.88% name *different* floors** (316,874 of 386,976). The certificate rates
  space the company does not occupy. For T1 the same figure is **0.00%** (0 of
  6,560) by construction. This is a **lower bound** on building-level
  mismatch, since only 5.31% of EPC addresses and 5.35% of registered
  addresses name a floor at all.

Sub-unit ambiguity across all matched pairs: 12.14% of pairs have an EPC
premises that is a sub-unit; 5.52% pair a sub-unit EPC with a registered office
naming no unit (so the firm is placed in the building, not the unit); 119,015
pairs name **different** units on the two sides.

Hand-audit samples of 50 pairs per tier are exported for inspection:
`data/processed/audit_sample_T1_exact.csv`, `audit_sample_T2_number_token.csv`.
Inspection of these is what produced the two diagnostics above (T2 pairs such as
EPC `THIRD FLOOR 167 169 GREAT PORTLAND ST` against registered office
`167 169 GREAT PORTLAND ST 5TH FLOOR`; `5TH FLOOR ONE CROYDON` against
`13TH FLOOR ONE CROYDON`).

Multiplicity: a matched premises hosts a mean of **10.25** companies (median 1,
max **30,608**; 54.77% host exactly 1). A matched company maps to a mean **1.77**
premises (max 100; 78.90% map to 1). *(Rev 2 corrects the Rev 1 draft's stale
§2.2 figures, mean 8.31, max 30,610, 1.57/72, against the shipped
`02_match_stats.json`; the manuscript quotes none of them, but the audit trail
claims every number is the shown command's output, so they are regenerated.)*

### 2.3 The primary analysis sample

**T1 (identical address string ⇒ same building *and* same named floor/unit)
AND a registered address hosting ≤ 5 companies (⇒ not a mass-hosting agent).**
Both conditions are necessary: T1 alone still matches firms to their agent's
building.

| Rule | Pairs | Companies | % of register | Premises | % of EPC premises |
|---|---:|---:|---:|---:|---:|
| T1 & addr ≤ 1 | 71,008 | 70,952 | 1.2372% | 71,008 | 7.2069% |
| T1 & addr ≤ 2 | 109,084 | 108,996 | 1.9006% | 90,046 | 9.1392% |
| T1 & addr ≤ 3 | 129,316 | 129,198 | 2.2529% | 96,790 | 9.8237% |
| **T1 & addr ≤ 5 (primary)** | **150,149** | **150,018** | **2.6159%** | **101,567** | **10.3085%** |
| T1 & addr ≤ 10 | 174,323 | 174,162 | 3.0369% | 104,828 | 10.6395% |
| T1 & addr ≤ 25 | 206,327 | 206,109 | 3.5940% | 106,833 | 10.8430% |
| T1 & addr ≤ 100 | 289,401 | 288,996 | 5.0394% | 108,491 | 11.0113% |

Estimation sample after requiring band, floor area, age and postcode area:
**150,018** (all 1,332 events retained). **Rev 2 no longer deletes on missing
SIC**, the Rev 1 draft required a non-missing SIC and so dropped 1,424 firms
carrying **201** of the 1,332 primary events (a 14.1% event rate, **199** of
them in Liquidation): companies in liquidation disproportionately carry no SIC
in the snapshot, so the deletion was **selection on the outcome inside a paper
about selection**. Missing SIC now enters every model as an explicit
`SIC_MISSING` level, exactly as the pipeline already pools rare levels. (The
superseded Rev 1 estimation sample was 148,594 / 1,131 events; both M1 specs are
reported in §4.2.)

### 2.4 The matched sample is selected, characterised, not assumed away (task 3c)

| | All register | Matched (any tier) | Matched T1 | **PRIMARY (T1 & ≤5)** |
|---|---:|---:|---:|---:|
| n | 5,734,779 | 1,298,385 | 485,112 | **150,018** |
| median age (years) | 5.86 | 6.31 | 6.07 | **5.00** |
| micro-entity accounts | 32.43% | 29.59% | 30.60% | **33.12%** |
| dormant accounts | 11.42% | 11.48% | 11.18% | **7.16%** |
| full accounts | 1.51% | 2.48% | 1.78% | **1.31%** |
| active | 90.91% | 90.57% | 91.44% | 89.85% |
| **median companies at reg. address** | 2.0 | **56.0** | **52.0** | **2.0** |
| **% at address hosting > 5** | 40.20% | **70.44%** | **69.08%** | **0.00%** |

**Matching without the filter selects *for* agent addresses**: the median
T1-matched firm sits at an address shared with **52** companies, against 2 on
the register. EPC premises are commercial buildings, and agent offices are
commercial buildings with certificates.

**Sector composition (% of group), the selection is systematic:**

| Section | All register | Matched T1 | **PRIMARY** | Shift |
|---|---:|---:|---:|---:|
| I Accommodation & food service | 5.48 | 9.11 | **20.29** | **+14.81** |
| G Wholesale & retail trade | 13.70 | 13.74 | **22.50** | **+8.80** |
| C Manufacturing | 4.36 | 3.92 | 5.10 | +0.74 |
| N Administrative & support | 7.29 | 6.97 | 4.70 | −2.59 |
| L Real estate | 11.43 | 13.03 | 7.71 | −3.72 |
| J Information & communication | 8.59 | 6.60 | **3.20** | **−5.39** |
| F Construction | 10.45 | 8.85 | 4.99 | −5.46 |
| M Professional, scientific & technical | 11.74 | 10.04 | **5.36** | **−6.38** |

The primary sample is **shops, pubs, restaurants and hotels**: businesses whose
registered office is their trading premises because they *have* customer-facing
premises. Professional services and IT, which use accountants' addresses or
operate from home, are systematically under-represented. It is also younger
(median 5.00 vs 5.86 years), more micro-entity (33.12% vs 32.43%), less dormant
(7.16% vs 11.42%) and less likely to file full accounts (1.31% vs 1.51%).

**Every estimate below is conditional on this selection.** The paper's estimand
is the efficiency-distress gradient among owner-occupied, premises-based small
firms, not among UK companies at large.

**A bug worth recording.** SIC 99999 is Companies House's *"Dormant Company"*
placeholder, which maps by division to section U ("Extraterritorial
organisations"); 98000 "Residents property management" maps to section T
("Household employers"). Mapping them by division mislabels 38k+ dormant shells
and ~59k flat-management companies. `common.py` now returns explicit
`DORMANT` / `RES_PM` / `NONTRADE` categories instead (`CH_ADMIN_SIC`). Real
extraterritorial bodies (99000) number 248.

---

## 3. Insolvency linkage and the observation window, `code/03_analysis.py`

### 3.1 Gazette → register link rates (task 4)

| Event type | Window | Notices | Co. number extracted | Linked to 2026 register | Link rate given number |
|---|---|---:|---:|---:|---:|
| winding_up_order | 2022-01-04…2024-12-31 | 8,388 | 96.85% | 6,459 | **79.51%** |
| administrator_appointment | 2022-01-05…2024-12-30 | 4,646 | 93.11% | 2,008 | **46.42%** |
| cvl_liquidator_appointment | **2023 only** | 21,517 | 99.06% | 6,719 | **31.52%** |
| cvl_resolution | **2023 only** | 21,165 | 13.08% | 777 | 28.07% |
| **ALL** | 2022-01-04…2024-12-31 | **55,716** | **65.57%** | **15,963** | **43.69%** |

These reproduce the shared-infrastructure figures exactly.

### 3.2 Why the survival design is NOT identified

Two structural facts, both measured here:

1. **The window is bounded and non-uniform.** Winding-up and administration span
   2022 to 2024; **both CVL notice types cover 2023 only**. CVL is the modal SME
   insolvency route, so a 2022 to 2024 hazard using all event types would show
   mechanically near-zero CVL hazard in 2022 and 2024. Two internally
   consistent windows are therefore used: **A** = 2023, all four event types;
   **B** = 2022 to 2024, winding-up + administration only.
2. **The register carries no dissolved companies.** `dissolution_date` is
   populated for **0 of 5,734,779** rows and no "Dissolved" status exists. The
   snapshot is the **only** source of registered addresses, and the address is
   the only way to link an EPC premises to a company. Therefore **every firm
   dissolved before 2026-07-01 is structurally absent from both the risk set
   and the event count.** Firms that failed in 2022 to 2024 and completed
   liquidation are gone; those still visible are those whose proceedings remain
   open in July 2026.

The link rates in §3.1 quantify the resulting selection and show it is **not
random**: compulsory liquidations, which take longest to close, survive on the
register at 79.51%, against 31.52% for CVLs. A hazard model on this risk set
would estimate the hazard of *slow* insolvency among *survivors*.

The bias has a direction. If low-rated premises raise failure risk, then firms
at low-rated premises are more likely to have failed **and dissolved**, hence
more likely to be absent. The surviving gradient is therefore **attenuated**,
and the estimates below are conservative with respect to the sign.

**This is not fixable with the data in hand** and is not worked around. It
requires either monthly register snapshots accumulated from now on
(`_shared-infrastructure/BLOCKERS.md` §5, Companies House publishes no historic
Basic snapshot) or the CH filing-history/streaming API. See `BLOCKERS.md` §1.

**Consequence for the paper:** the specified discrete-time hazard / survival
model is **reported as not identified**. What *is* identified is a
cross-sectional association between premises efficiency and an **open
insolvency process** on the 2026 register, conditional on covariates and on the
sample selection of §2.4.

### 3.3 Class imbalance (task 5), insolvency is a rare event

| Outcome | n | Events | Rate | Ratio |
|---|---:|---:|---:|---|
| open insolvency (register status, 2026-07-01) | 150,018 | 1,332 | **0.888%** | 1 in 113 |
| open insolvency, strict (terminal only) | 150,018 | 1,247 | 0.831% | 1 in 120 |
| Gazette winding-up/admin 2022 to 2024 | 150,018 | 263 | 0.175% | 1 in 570 |
| Gazette notice 2023 (all types) | 150,018 | 113 | **0.075%** | **1 in 1,328** |

The Gazette-linked outcomes are **underpowered by construction**: after
survivorship attrition only 113 of 150,018 primary-sample firms carry a 2023
notice.

---

## 4. Results

### 4.1 Descriptive: open insolvency by band (primary sample)

| Band | n | Events | Rate |
|---|---:|---:|---:|
| A+ | 101 | 0 | 0.000% |
| A | 2,835 | 20 | 0.705% |
| B | 27,219 | 213 | 0.783% |
| C | 55,176 | 422 | 0.765% |
| D | 40,797 | 396 | 0.971% |
| E | 19,383 | 215 | 1.109% |
| **F** | 2,175 | 35 | **1.609%** |
| G | 2,332 | 31 | 1.329% |

### 4.2 The core question (task 5), M1, and why it survives clustering

Logit; reference band **C**; controls SIC section, log floor area (m²), firm age
(years), postcode area (105 levels). Band **A+ pooled into A** (101 firms, 0
events ⇒ perfect separation). Levels with <100 observations or zero events are
pooled to `OTHER` by a pre-specified rule (`_pool_levels`), the standard
fixed-effects treatment of no-variation groups; without it the optimiser
diverges and **no coefficient is reportable**. Fitted by IRLS; convergence is
asserted and non-converged models are withheld. **Rev 2: missing SIC is an
explicit `SIC_MISSING` level (not deleted), and standard errors are
cluster-robust** at the premises level (and, identically here, the
registered-address level). The band regressor is constant within premises, so
**the clustered column is the inference; the iid p is shown only for contrast.**

**M1, open insolvency, primary sample. n = 150,018; 1,332 events; 101,482
premises (1.48 firms/premises); pseudo-R² = 0.166.**

| Term | Odds ratio | 95% CI (premises-clustered) | p (clustered) | p (iid) |
|---|---:|---|---:|---:|
| band A | **0.466** | 0.271 to 0.799 | **0.0055** | 0.0014 |
| band B | 0.906 | 0.746 to 1.100 | 0.319 | 0.263 |
| band C | *reference* | | | |
| band D | **1.213** | 1.030 to 1.429 | **0.0203** | 0.0082 |
| band E | **1.388** | 1.140 to 1.689 | **0.0011** | 0.00019 |
| **band F** | **2.034** | **1.380 to 2.999** | **0.00034** | 0.00014 |
| band G | 1.553 | 0.983 to 2.454 | 0.059 | 0.029 |
| log floor area (m²) | 1.176 | 1.113 to 1.243 | 8.8e-9 | 3.9e-12 |
| age (years) | 1.045 | 1.043 to 1.048 | 1.8e-213 | 5.0e-229 |

**M1 survives clustering**, and this is itself a result. Because the filtered
sample averages ~1.5 firms per premises, premises clustering barely moves its
precision: band F stays at OR 2.03 (p = 3.4e-4) and band A at 0.47 (p = 5.5e-3).
Contrast M4 (§4.3), where premises clustering widens the naive band-A
interval until it covers 1.0 (0.861 to 7.359, p = 0.092) and every band term
loses conventional significance. A premises-clustered standard error, the correct default
for any premises-level regressor, is therefore a **cheap diagnostic that flags
the artefact loudly**: it collapses the contaminated model and leaves the clean
one intact.

**The gradient is monotone A→F in the endpoints.** Band G (2,332 firms, 31
events) is now reported honestly: its OR is 1.55 but its clustered interval
includes 1 (p = 0.059), and its path across the exclusion threshold is erratic
(§4.3), it is **not** a clean part of the monotone gradient and is not presented
as one. Larger and older firms are more likely to be in an open insolvency
process, consistent with larger/older firms taking longer to liquidate, the
survivorship channel of §3.2.

Robustness (full output in `03_analysis_stats.json` → `models`; band F p is
premises-clustered):

| Model | band A | band D | band E | band F | band F p (clustered) |
|---|---:|---:|---:|---:|---:|
| M1 open insolvency, primary (n=150,018, 1,332 ev.) | 0.466 | 1.213 | 1.388 | 2.034 | 3.4e-4 |
| M1s strict (terminal insolvency only), n=150,018, 1,247 ev. | 0.358 | 1.188 | 1.367 | 2.004 | 6.8e-4 |
| M4b excluding dormant/non-trading shells, n=147,988, 1,314 ev. | 0.448 | 1.194 | 1.375 | 2.031 | 3.5e-4 |
| M5 + sector energy intensity (no section FE), n=145,567 | 0.574 | 1.224 | 1.443 | 2.133 | 2.7e-4 |
| M6 with band × intensity interactions, n=145,567 | 0.505 | 1.213 | 1.398 | 2.066 | 4.7e-4 |
| **M1x** primary minus IP-signature addresses, n=149,774, 1,141 ev. | 0.462 | 1.098 | 1.276 | 2.131 | 1.7e-4 |

**The reverse-causality channel of §4.3 leaks through the ≤5 filter too.** 244
primary firms sit at IP-signature addresses, carrying 191 events (14.3% of M1's
events). **M1x** removes them: the endpoints are robust (band A 0.46, band F
2.13, both still significant) but the middle of the gradient weakens, **band D
falls to 1.10 (p = 0.25), losing significance**, and band G to 1.18 (p = 0.48).
"Monotone A through F" is therefore an endpoint statement; the interior of the
gradient is partly the same IP channel that drives M4. (M1x conditions on an
outcome-derived address property, so it is a diagnostic, not the recommended
estimator; the ≤5 screen remains the recommendation.)

### 4.3 The identification problem, quantified as a result, M4

**M4, the identical model on all T1 matches, with no concentration filter.
n = 485,112; 10,955 events (2.258%, ~2.5× the primary rate).** Inference is
premises-clustered (109,088 clusters); the iid column is shown only to expose
the collapse.

| Term | Odds ratio | 95% CI (clustered) | p (clustered) | p (iid) |
|---|---:|---|---:|---:|
| **band A** | **2.518** | 0.861 to 7.359 | **0.092** | **1.5e-73** |
| band B | 1.817 | 0.839 to 3.936 | 0.130 | 7.8e-92 |
| band D | 1.469 | 0.846 to 2.550 | 0.172 | 5.6e-42 |
| band E | 1.174 | 0.584 to 2.362 | 0.653 | 3.0e-05 |
| **band F** | **0.643** | 0.350 to 1.180 | 0.154 | 0.00029 |
| band G | 1.701 | 0.472 to 6.133 | 0.417 | 5.1e-08 |

**The gradient inverts, but the "overwhelming significance" was an iid
artefact.** Without the exclusion rule, band A premises appear *2.5× more*
insolvency-prone than band C and band F *less* so, the opposite of M1. Under iid
standard errors this is reported at p ≈ 1e-73 (and at **p = 4.5e-78** on the
exact Rev 1 specification the referee refit, M4r1: listwise SIC deletion, band
A OR 2.62). **But the band is one number per premises, and one matched premises
hosts up to 30,608 companies sharing a single certificate.** Premises-clustered,
every M4 band term loses conventional significance: **band A p = 0.092**
(0.080 on the Rev 1 spec, the referee's number), band F p = 0.15. Treating
tens of thousands of replicates of one building's certificate (up to 30,608 at a
single premises) as independent observations is exactly the error the paper is
about; the naive model commits it in its own inference. The *inversion* survives (the point estimate is real, present in raw
unadjusted rates); the *precision* does not.

**Any study that joins EPC to Companies House on address without a concentration
screen recovers this artefact.** The screen, and the premises-clustered SE that
exposes it, is the paper's central methodological contribution.

#### The corrected mechanism: an inverted U driven by insolvency practitioners

The Rev 1 draft attributed the inversion to "agent offices … well-rated A/B
buildings hosting high-insolvency shells." **The red team falsified this, and the
pipeline now confirms the correct mechanism.** The event rate by registered-office
concentration is **not monotone in concentration, it is an inverted U**
(`mechanism.event_rate_by_concentration_T1`, over all 485,112 T1 firms):

| Companies at reg. address | n | Events | **Event rate** | Share of T1 events | A/B-band share | Events at IP-signature addr. |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 70,952 | 608 | 0.86% | 5.5% | 19.3% | 0 |
| 2 to 5 | 79,066 | 724 | 0.92% | 6.6% | 20.8% | 191 |
| 6 to 20 | 47,870 | 638 | 1.33% | 5.8% | 26.5% | 338 |
| 21 to 100 | 91,108 | 1,635 | 1.79% | 14.9% | 23.9% | 1,211 |
| **101 to 1,000** | 146,103 | 7,225 | **4.95%** | **66.0%** | 21.9% | **6,383** |
| **1,001+** | 50,013 | 125 | **0.25%** | 1.1% | 24.4% | 0 |

Two facts sink the Rev 1 story. First, the **mega-agent stratum (1,001+ companies
per address) has the *lowest* event rate in the table (0.25%)** and contributes
just 1.1% of events, formation-agent shells are overwhelmingly young, live
companies, not insolvent ones. The address the title names (71 to 75 Shelton Street,
75,522 companies) has **zero** T1 matches and enters no regression; the largest
concentration in any estimation sample is 9,055 (86 to 90 Paul St, band **D**). The
population the title leads with is the *least* relevant to the artefact.

Second, the stratum carrying **66% of the inversion (101 to 1,000)** is dominated by
a different institution: **insolvency practitioners' offices**. When a liquidator
or administrator is appointed, the failed company's registered office is routinely
migrated to the practitioner's own office, so those addresses accumulate a
resident population that is **insolvent by construction of the address field**.
Screening the full register for addresses hosting ≥3 companies of which ≥50% are
in an open insolvency status flags **2,767 addresses** (76,339 companies), and
**8,123 of the 10,955 unfiltered T1 events (74.1%) sit at them**, 6,383 of them
in the 101 to 1,000 stratum alone. (The registered-office-migration rule is inferred
here from the data; the manuscript's Section 2 must add and cite the insolvency
institution, a company's registered office being changed to the office-holder's
premises on appointment, no external citation was added to `verified.csv` for a
Rev-2 computation.) This is **reverse causality**: the outcome moves the
regressor. It is not linkage error of any classical kind (the string match is
correct and the address is genuinely current), a *stronger* and previously
undocumented failure mode than the Rev 1 story.

> **v2 status of the two sentences above.** The institutional label
> ("insolvency practitioners' offices") and the temporal direction ("the outcome
> moves the regressor") are **UNTESTED**, which is not the same as false. The
> attack designed to certify the label was ruled inadmissible on its own control,
> and the direction is not measurable in this workspace at all: one snapshot at
> 2026-07-01, no address history, no dissolution date. What *is* certified is the
> channel, by §4.3a. The manuscript states both limits where the label appears.

**The A/B tilt the Rev 1 mechanism required is trivially small.** Addresses
hosting >5 companies are only **23.5%** A/B-banded against **20.1%** for the ≤5
primary sample, a **3.4 pp** difference, far too weak to reverse a sign. The
inversion is not a diffuse property of agent buildings; it is a handful of IP
offices whose residents are insolvent by construction.

**IP-office decomposition** (the inversion, isolated):

| Model | n | Events | band A OR | band F OR | band G OR |
|---|---:|---:|---:|---:|---:|
| M4 all T1 (Rev 2) | 485,112 | 10,955 | **2.518** | 0.643 | 1.701 |
| M4r1 all T1 (Rev 1 spec; referee's refit) | 476,437 | 10,625 | **2.621** | 0.625 | 1.564 |
| **M4x1** − 3 largest **band-A** IP offices (3 of 2.7 M), **WITHDRAWN** | 484,567 | 10,461 | 0.522 | 0.640 | 1.798 |
| **M4x2** − all 2,767 IP-signature addresses | 475,789 | 2,832 | **0.761** | 1.164 | 1.466 |

**WITHDRAWN (v2, 2026-08-07): the M4x1 three-address decomposition.** The row
reproduces exactly on independent recomputation and the arithmetic is not in
dispute: dropping 26 Stroudley Rd, Brighton (265 matched firms, 263 in open
insolvency; band A), Riverside House, Irwell St, Manchester and 340 Deansgate,
Manchester moves M4 band A from 2.518 to 0.522. The inference is withdrawn
because the three addresses were selected on band A, on an outcome-defined
signature and on size, and then reported to move the band A coefficient. A
hand-written candidate list of that kind is inadmissible under protocol v2
rule 1 whatever it returns. Do not quote M4x1 as evidence. Its replacement is
§4.3a below. Removing *all* IP-signature addresses (M4x2) drops band A to 0.76
and the band-F "protection" (0.64) disappears entirely (1.16, n.s.), but 74% of
the events leave with them by construction of the screen, so M4x2 is a
diagnostic decomposition rather than evidence about the channel.

#### 4.3a The leave-self-out screen and its event-matched placebo (v2, A3)

Referee 1's "natural refinement", named in the manuscript and never run before
the v2 round. For firm *i* at address *a*, count the companies at *a* other than
*i* in an open insolvency status; flag *i* when that count is at least *k* and is
at least half of the other residents, with at least three residents. The flag
never uses the focal firm's own status, so it cannot remove a firm on account of
its own event. Swept over every integer *k* to the observed maximum of 647,
collapsed to the 24 distinct flag sets the grid produces
(`results/v2_a3.json`, `code/v2/a3_leaveout_windows.py`):

| k | n | Events | band A OR (p, address-clustered) | band F OR | Firms removed | Events removed |
|---:|---:|---:|---|---:|---:|---:|
| 1 | 475,655 | 2,955 | 0.750 (0.465) | 1.179 | 9,457 | 8,000 |
| **6 (minimum)** | 476,231 | 3,195 | **0.703** (0.357) | 1.133 | 8,881 | 7,760 |
| 50 | 477,208 | 3,986 | 0.804 (0.517) | 0.979 | | |
| 100 | 478,209 | 4,832 | 1.389 (0.472) | 0.993 | | |
| 647 | 485,111 | 10,955 | 2.518 (0.092) | 0.643 | 1 | 0 |

Band A is below 1.00 at every *k* from 1 to 75; above *k* = 100 the screen
empties and the coefficient returns to its baseline. **Event-matched placebo at
k = 6:** removing the same number of firms and events from *unflagged* addresses,
matched on companies-per-address decile and EPC band, 20 draws, SEED=0, leaves
band A between **2.774 and 2.789**. An event-matched removal of the same size
from anywhere else moves band A *away* from 1.0. The observed 0.703 is nowhere
near that distribution.

Read with the qualification the numbers carry: **under address clustering band A
is nowhere individually distinguishable from 1.0 across the whole sweep**, from
2.518 (p = 0.092) to 0.703 (p = 0.357). The channel claim rests on the contrast
between the screened removal and the matched placebo, not on interval
separation, and the manuscript now says so in §6.

**Threshold sensitivity, now with band G and clustered p**
(`threshold_sensitivity_band_gradient`; p_c = premises-clustered):

| N (drop addresses > N) | n | Events | band A OR (p_c) | band F OR | **band G OR (p_c)** |
|---|---:|---:|---:|---:|---:|
| 1 | 70,952 | 608 | 0.467 (0.043) | 1.645 | 1.241 (0.47) |
| 2 | 108,996 | 913 | 0.394 (0.008) | 1.566 | 1.349 (0.21) |
| 3 | 129,198 | 1,094 | 0.475 (0.015) | 1.587 | 1.784 (0.012) |
| **5** | **150,018** | **1,332** | **0.466 (0.006)** | **2.034** | **1.553 (0.059)** |
| 10 | 174,162 | 1,628 | 0.746 (0.383) | 1.680 | 2.013 (0.002) |
| 25 | 206,109 | 2,061 | 0.832 (0.599) | 1.340 | 1.909 (0.005) |
| 50 | 240,622 | 2,635 | 0.699 (0.294) | 1.184 | 1.636 (0.040) |
| 100 | 288,996 | 3,605 | 0.732 (0.320) | 1.103 | **3.449 (0.033)** |
| **no filter** | **485,112** | **10,955** | **2.518 (0.092)** | **0.643** | 1.701 (0.417) |

**The path is not smoothly monotone, and the Rev 1 narrative about it is
corrected on two points.** (i) Band A attenuates toward 1 through N ≤ 100 and
then *jumps* to 2.52 only when the deep tail (the 101 to 1,000 IP hubs) enters, the
inversion requires the hubs, it is not a gradual drift. (ii) **Band G is erratic
and is now shown, not hidden.** Rev 1's §5.1 presented band G's swing as a *cured*
non-convergence artefact and Rev 1's threshold table omitted the band; but the
shipped, fully **converged** path still swings (here 1.24 → 3.45; on the Rev 1
listwise-SIC specification the referee refit, **0.83 → 3.32, p = 6e-27** at
N ≤ 100). The convergence guard fixed silent non-convergence, it did not and
could not fix the G path, which is a genuine, converged feature of the data (the
11 to 100 stratum's G-rate is high, consistent with G-rated buildings hosting IP and
agent operations). **N ≤ 5 remains well-evidenced** (any N ≤ 5 gives the same
qualitative answer for bands A and F), but the attenuation is *toward 1 with
instability where hub addresses enter*, not the smooth monotone descent Rev 1
claimed.

### 4.4 Gazette-event outcomes, null, and underpowered

**M2, Gazette notice 2023 (window A, all event types). n = 150,018; 113 events.**
No band coefficient approaches significance (band A OR 0.565, p = 0.44; band F
OR 0.631, p = 0.65; clustered CIs are wider still). **M3, winding-up/admin
2022 to 2024 (window B). n = 150,018; 263 events.** Likewise null (band A OR 0.490,
p = 0.17; band F OR 0.509, p = 0.35).

These are honest nulls on 113 and 263 events after survivorship attrition, not
evidence against the M1 association. In both, log floor area and age remain
significant, confirming the models are estimating something. (M2's F-band
interval spans two orders of magnitude on 4 events at F, a quasi-separated Wald
interval; a Firth-penalised refit is the appropriate robustness for the Gazette
outcomes and is noted for the manuscript.)

### 4.5 The 2022 to 23 energy shock, NOT IDENTIFIED

The specified design (efficiency × sector energy intensity, diff-in-diff around
the shock) **cannot be estimated**: the Gazette sample begins **2022-01-01** and
the energy shock began in 2021 Q4. **There is no pre-shock period in the data**,
so there is no pre-trend and no difference to difference. Extending the Gazette
pull back to ~2015 is costed at 3 to 6 overnight windows in
`_shared-infrastructure/docs/SCALE-PLAN.md` §3.

What *is* computable is a cross-sectional association, using ONS energy
intensity by SIC section (2019, TJ per £m; UK-8 artefact, 20 sections; 97.03%
of the primary sample carries an intensity value):

- **M5** (no section FE, so the main effect is identified; n = 145,567):
  `log_intensity` OR **1.087** (95% CI 1.033 to 1.144, p = 0.00125; premises-clustered
  p = 0.00125, unchanged, since the primary sample is ~1.5 firms/premises). Firms
  in more energy-intensive sectors are more likely to be in an open insolvency
  process. Sector composition is **not** absorbed here, and the intensity variable
  is itself section-level (20 sections, too few to cluster the *intensity* main
  effect on), so this is indicative only.
- **M6** (section FE retained; intensity is a section-level regressor and is
  therefore **collinear with section FE**, so its main effect is absorbed and
  deliberately omitted; n = 145,567): all six band × intensity interactions are
  null (band F × intensity OR 0.921, p = 0.621; band E × 1.084, p = 0.311).
  **No measured steepening of the efficiency-distress gradient in
  energy-intensive sectors.** WITHDRAWN (v2, 2026-08-07): the earlier reading,
  that "the null points *away* from an energy-operating-cost channel and toward
  band F as a proxy for building quality, location, landlord type or premises
  vintage", is withdrawn. The null is underpowered: the minimum detectable band F
  by intensity interaction odds ratio in this design is **1.633** (band E 1.247),
  from the clustered standard error of the fitted interaction, so a 63%
  steepening could not reliably have been detected. Report the null as
  underpowered and do not read a channel off it. The association itself is
  reported, not interpreted causally (§3.2, §4.6 tenure caveat).

An earlier specification that included both `log_intensity` and section FE
returned z = 0.00 with CI [0, ∞], the collinearity signature. It was diagnosed
and removed rather than reported.

### 4.6 Non-domestic MEES, descriptive break, design not identified

F/G share of certificates lodged for **"Property to let"** transactions
(570,405 of 1,235,370 certificates = 46.17%):

| Year | Let certificates | F/G | F/G share |
|---:|---:|---:|---:|
| 2012 | 37,951 | 9,107 | 23.997% |
| 2015 | 18,773 | 3,450 | 18.378% |
| **2017** | 23,675 | 2,464 | **10.408%** |
| **2018** ← F/G ban on new lettings (1 Apr) | 34,515 | 1,246 | **3.610%** |
| 2019 | 40,702 | 863 | 2.120% |
| 2021 | 45,254 | 745 | 1.646% |
| **2022** | 58,190 | 610 | **1.048%** |
| **2023** ← F/G ban on all lettings (1 Apr) | 77,233 | 447 | **0.579%** |
| 2024 | 55,419 | 412 | 0.743% |
| 2026 (part) | 23,865 | 171 | 0.717% |

The F/G share of let-transaction certificates falls **10.41% → 3.61% across the
April 2018 boundary** and roughly halves again across April 2023 (1.048% →
0.579%). Quarterly series in `03_analysis_stats.json` →
`mees.fg_share_by_quarter_let_transactions`.

**Assessed honestly, this does not identify a MEES effect on firm distress:**

1. The break is **mechanically consistent with compliance itself**: an F/G
   property may not be let, so F/G let-certificates stop being lodged. It is
   equally consistent with selective non-lodgement or with re-assessment to
   clear the threshold. The register cannot separate these.
2. We observe **certificates, not tenancies**. There is no tenancy start date
   and no landlord/tenant flag, so the treated population (landlords of F/G
   stock) is not observable.
3. The firm-level design would need to know which matched firm is the landlord
   and which the occupier. Companies House gives neither.

**Reported as a descriptive compositional break, not a causal estimate.**

### 4.7 v2 additions: robustness the Rev 2 round declined or never ran

Three results computed in the adversarial v2 round, all admissible, all now in the
manuscript. Machine-readable outputs in `results/v2_a5.json`, `results/v2_a6.json`,
`results/v2_a9.json`; scripts in `code/v2/`.

**(a) Certificate vintage (A5).** Declined at Rev 2 on the ground that neither control
"was part of the recomputed pipeline". Run:

| Variant | n | band F OR | 95% CI | p |
|---|---:|---:|---|---:|
| Lodgement-year FE (14 levels) | 150,018 | 1.927 | 1.281 to 2.898 | 0.0016 |
| Latest certificate lodged 2019+ | 106,436 (922 ev.) | 2.719 | 1.331 to 5.556 | 0.0061 |
| Transaction-type FE (5 levels) | 150,018 | 2.035 | 1.380 to 3.001 | 0.00034 |

Band × lodgement-decade joint test p = 0.765. Across these three variants taken one at a
time, no interval covers 1.0 and no point estimate falls below 1.380.

**That sentence is about three variants and is not a bound over specifications, and §4.8
measures the difference.** Over the 360 admissible specifications enumerated from the
pipeline's own code, 153 of the band F intervals cover 1.0 and five band F point estimates
fall below 1.380, all five of them carrying lodgement-year fixed effects, the very control
this row is about. The lowest is **1.273** (premises-clustered 95% CI 0.644 to 2.519,
p = 0.49) at N = 1 with the open-insolvency outcome, lodgement-year fixed effects and the
postcode + primary-number concentration key. What the vintage arms do establish, and what §4.8 establishes more
strongly than three one-at-a-time variants can, is **direction**: band F exceeds 1 with
lodgement-year fixed effects at every concentration cut in the space. The direction of the
gradient is not a certificate-vintage artefact; its magnitude and its precision are not
bounded by these three rows.

**(b) Clustering ladder and refilter (A6).** Nine levels enumerated from the parsed
address columns. Band F's point estimate is 2.03384 at every level; only the covariance
moves. Clustered p from **2.1e-4** (postcode area) to **4.5e-4** (local authority); every
level clears 50 clusters (sparsest: postcode area, 105). Standard error moves only between
**0.1915 and 0.2023**, against **0.1867** iid, M1 is insensitive because, once the
concentration filter has run, within-cluster dependence has almost nowhere to live. Refilter:
concentration recomputed register-wide at postcode + primary street number, primary sample
reselected at N ≤ 5, n = **140,343** (6.45% of firms lost), 1,126 events, band F **1.906**
(1.243 to 2.922), p = 0.0031, band A 0.547 (p = 0.037). That point estimate is inside the
interval M1 reports in §4.2, which is a statement about this one refilter variant and not a
bound over specifications; the concentration key it changes is one of the seven dimensions
crossed in §4.8, where band F falls to 1.273 once that key is taken together with the N = 1
threshold and lodgement-year fixed effects.

**(c) Threshold grid, hole filled (A9).** 51 points: every integer 1 to 40, then 45, 50, 60,
70, 80, 90, 100, then the realised values nearest 150, 500 and 2,000, plus the maximum
(9,055 = no filter). N = 4, never run before, gives band A 0.454 (p = 0.0070), band F 1.875,
n = 141,398, 1,241 events. Band A clustered p at N = 1..5 is 0.043, 0.0084, 0.0148, 0.0070,
0.0055; it holds at N = 6 (0.0014), 7 (0.00038) and 8 (0.032) and **first loses significance
at N = 9** (p = 0.201). Two facts against the paper's own interest, both now printed in §7.5
of the manuscript: the least favourable point inside the claimed-stable region is **N = 1 at
p = 0.043**, and **band F is at its maximum over all 51 points at exactly the chosen N = 5**
(2.034, against 1.875 at N = 4, 1.971 at N = 6 and 1.566 at N = 2).

**(d) Power for the M6 null (A8, inadmissible).** Recorded, not adjudicated: the minimum
detectable band F × intensity interaction odds ratio is **1.633** (band E 1.247). The attack
that was to supply the power warrant failed its own control and is inadmissible, so C8 is
UNTESTED and §4.5's null carries no warrant beyond this number.

### 4.8 The specification envelope: 360 admissible cells, not one

Measured 2026-08-07 by `_shared-tools/candidate_space.py` v1.0; full record, including the
parsed sources with their sha256 and the 27 dismissed constructs, in
`attacks/ENVELOPE-CHECK.md`, which is the authority for everything in this section. Every
cell is fitted through the paper's own estimator (`code/v2/_v2design.py`, which rebuilds
`code/03_analysis.py::fit_logit`); the base cell returns the published row to every
published digit (band F 2.03384, 1.3795 to 2.9985, p = 3.378e-4; band A 0.46558; n =
150,018, 1,332 events, 101,482 premises clusters).

Seven dimensions were read off the pipeline by AST extraction, never supplied by hand:
concentration cut N at each realised value from 1 to 5, either open-insolvency definition,
either missing-SIC rule, sector intensity off or on, the band × intensity interaction off or
on, three certificate-vintage settings (none, lodgement-year FE, transaction-type FE), and
both concentration keys (`reg_addr_key`, postcode + primary number). **480 product, 120
inadmissible (the interaction is undefined without the intensity column), 360 admissible,
360 evaluated, 0 skipped**; the 360 produce 240 distinct fits, because with intensity on the
missing-SIC switch drops the same rows either way.

**Whole certified space, 360 cells.** Winning cell beside every extreme:

| | value (premises-clustered 95% CI, p) | winning cell |
|---|---|---|
| band F **minimum** | **1.273** (0.644 to 2.519, p = 0.49); n = 62,331, 500 events | N = 1, open insolvency, SIC-missing category, no intensity, no interaction, lodgement-year FE, postcode + primary-number key |
| band F maximum | 2.133 (1.420 to 3.206, p = 2.7e-4); n = 145,567, 1,108 events | N = 5, open insolvency, sector intensity (no section FE), no vintage FE, `reg_addr_key` |
| band A minimum | 0.165 (0.044 to 0.613, p = 7.1e-3); n = 69,659, 459 events | N = 1, terminal insolvency, band × intensity interaction, transaction-type FE, `reg_addr_key` |
| band A **maximum** | **0.726** (0.379 to 1.389, p = 0.33); n = 128,895, 887 events | N = 4, open insolvency, sector intensity (no section FE), transaction-type FE, postcode + primary-number key |

**Holding the defended cut N ≤ 5 fixed, 72 cells.**

| | value (premises-clustered 95% CI, p) | winning cell |
|---|---|---|
| band F minimum | 1.811 (1.148 to 2.858, p = 0.011) | N = 5, terminal insolvency, lodgement-year FE, postcode + primary-number key |
| band F maximum | 2.133 (1.420 to 3.206, p = 2.7e-4) | N = 5, open insolvency, sector intensity, no vintage FE, `reg_addr_key` |
| band A minimum | 0.358 (0.193 to 0.665, p = 1.2e-3) | N = 5, terminal insolvency, no intensity, no vintage FE, `reg_addr_key`, which is the cell §4.2's robustness table publishes as M1s |
| band A maximum | 0.714 (0.379 to 1.347, p = 0.30) | N = 5, open insolvency, sector intensity, transaction-type FE, postcode + primary-number key |

**What survives and what does not.** Band F exceeds 1 and band A falls below 1 at **every
one of the 360 cells**, without exception, so the direction of the endpoint gradient is
measured over the whole space rather than asserted from one-at-a-time variants. The
magnitude and the precision do not: the headline 2.034 sits at the **94th percentile** of
the 360 values (20 cells exceed it, 339 fall below); **153 of 360** band F intervals cover
1.0 and **125 of 360** band A intervals do; **5 of 360** band F point estimates fall below
the published interval floor of 1.380, all five carrying lodgement-year fixed effects; and
band F falls below 1.906, the lowest value published anywhere in §4.2 or §4.7 (the M1r
refilter), in **259 of 360** cells. At N ≤ 5 no band F interval covers 1.0 (0 of 72), but band A's covers it in
**28 of 72**, and in 4 of the 18 cells that additionally hold the paper's own SIC rule and
`reg_addr_key`, where band A still reaches 0.677 (0.378 to 1.215, p = 0.19).

**A one-at-a-time star would have missed the corner.** The star through the published cell
touches 11 of 360 cells (3.06%): band F [1.566, 2.133] against the true [1.273, 2.133], band
A [0.358, 0.574] against the true [0.165, 0.726].

**The 360 is a floor on the space, not the whole of it.** `D_threshold` is runtime-derived;
three published arms (the 2019-onward vintage restriction, M4b's dormant exclusion, M1x's
IP-signature exclusion) are on/off sample switches with no enumerable level set. Probed at
the certified extremes they push the range **further out, not back**: the 2019-onward
restriction raises the band A maximum from 0.726 to **0.763**. The cluster ladder of §4.7(b)
is an interval axis, not a specification dimension, and was dismissed with a written reason
rather than omitted. Verdict recorded in `attacks/ENVELOPE-CHECK.md` §4: **WEAKENED**, the
direction surviving and the published magnitude and precision not.

**Where this landed in the manuscript.** Section 7.3 carries the range with the winning
cells; Section 7.6 narrows the vintage claim to direction and its Table 13 note points at
the wider range; Section 10 states the direction claim with the least favourable cell beside
it. The response letter's Referee 2 MAJOR 2 reply is narrowed to match.

---

## 5. Figures

All 300 dpi, Okabe-Ito colour-blind-safe palette, SI units, produced by
`.venv/bin/python code/04_figures.py`. Captions are self-contained.

**`figures/Figure_1_matching_funnel.png`**
> **Figure 1. Matching funnel: EPC non-domestic premises to Companies House firms.**
> Real N surviving each stage. Panel A, premises side: 1,302,387 certificates
> lodged 2012 to 2026 → 1,235,370 after deduplication to premises × certificate-date
> → 985,276 distinct premises → 985,274 with a usable postcode and address →
> 109,183 (11.1%) matched to at least one company on an exact normalised address
> → 101,567 (10.3%) surviving the registered-office concentration filter. Panel
> B, firm side: 5,734,779 companies on the 2026-07-01 register → 5,633,517
> (98.2%) with a usable address → 485,112 (8.5%) matched to an EPC premises →
> 150,018 (2.6%) in the primary sample (address hosting ≤5 companies) → **150,018
> in the estimation sample** (missing SIC retained as an explicit category; Rev 1
> deleted 1,424 firms here). Percentages are of each panel's first row.

**`figures/Figure_2_band_by_sector.png`**
> **Figure 2. EPC asset-rating band composition by SIC section**, primary matched
> sample (exact address match; registered address hosting ≤5 companies).
> Horizontal bars give the within-section percentage of matched premises in each
> band A to G; sections are ordered by combined D to G share (worst-rated first) and
> those with fewer than 500 matched premises are omitted. n per section in the
> label. Companies House administrative SIC codes are shown as their own
> categories (Dormant 99999; Residents property management 98000; Non-trading
> 74990) rather than forced into the SIC 2007 section they map to by division.

**`figures/Figure_3_regoffice_concentration.png`**
> **Figure 3. The registered-office problem: Companies House records an agent's
> address, not the trading premises.** (a) Complementary CDF of companies per
> registered address (log to log), over 2,732,427 distinct addresses holding
> 5,633,517 companies; the distribution is extreme-tailed, maximum 75,522 at one
> address; dashed line marks the N=5 exclusion rule. (b) Share of all companies
> sitting at addresses hosting more than N companies: 60.5% share with at least
> one other firm, 40.9% at addresses hosting >5, 23.0% at addresses hosting >100.
> (c) The twelve largest hosting addresses, all formation-agent or
> registered-office-service premises. Because one building can appear under
> several normalised strings (71 to 75 Shelton Street appears twice), these are
> conservative; postcode-level concentration reaches 88,424 companies in
> WC2H 9JQ.

**`figures/Figure_4_insolvency_by_band.png`**
> **Figure 4. Open insolvency by EPC asset-rating band** (association among
> survivors, not a hazard: see §3.2). (a) Unadjusted share of primary-sample
> firms in an open insolvency process on the 2026-07-01 register, by band, with
> Wilson 95% intervals and n per band. (b) Adjusted odds ratios versus band C
> from M1 (logit, n=150,018, 1,332 events; controls SIC section, log floor area,
> age, postcode area), with **premises-clustered 95% CIs**, log scale: band F
> 2.03 (1.38 to 3.00), band A 0.47. (c) Sensitivity to the exclusion rule: band A,
> band F **and band G** odds ratios as the threshold N is relaxed from 1 to no
> filter (band G shown as a dotted line, its converged path is erratic and is
> reported, not omitted). The A and F gradient is stable for N≤5; band A
> attenuates toward 1 and then jumps to 2.52 only when the deep-tail IP hubs
> enter (no-filter). The y-axis is scaled to the data so the no-filter inversion
> point is not clipped.

**`figures/Figure_5_event_rate_by_concentration.png`** *(new, Rev 2 headline)*
> **Figure 5. The corrected mechanism: event rate by registered-office
> concentration is an inverted U.** Share of T1-matched firms in an open
> insolvency process, by the number of companies registered at the firm's
> registered address (all 485,112 T1 firms). The rate rises 0.86% → 4.95% from
> singletons to the 101 to 1,000 band, then **collapses to 0.25% at 1,001+**, the
> mega-agent stratum (the address class the title's "75,522 companies" names) has
> the *lowest* rate and contributes 1.1% of events. The 101 to 1,000 peak
> (vermillion) carries 66% of events and is dominated by **insolvency
> practitioners' offices**: a failed firm's registered office is migrated to its
> liquidator on appointment, so 6,383 of that band's 7,225 events sit at
> majority-insolvent ("IP-signature") addresses. Across all strata, **74.1% of
> unfiltered T1 events sit at IP-signature addresses**, reverse causality (the
> outcome moves the regressor), not linkage error. This figure replaces the Rev 1
> "well-rated agent buildings" story, whose A/B tilt (3.4 pp) is far too weak to
> reverse a sign.

---

## 6. What could NOT be computed

| Item | Status | What would unblock it |
|---|---|---|
| **Firm-level survival / discrete-time hazard** | **Not identified.** The register carries 0 dissolved companies, and it is the only source of addresses. Risk set and events are both conditioned on survival to 2026-07-01; link rates differ 79.5% (winding-up) vs 31.5% (CVL), so the selection is non-random. | Monthly Basic snapshots accumulated from now on, or CH filing-history/streaming API. `BLOCKERS.md` §1. |
| **2022 to 23 energy-shock diff-in-diff** | **Not identified, no pre-period.** Gazette sample starts 2022-01-01; the shock began 2021 Q4. | Gazette pull back to ~2015: 3 to 6 overnight fair-use windows, `SCALE-PLAN.md` §3. `BLOCKERS.md` §4. |
| **MEES 2018/2023 causal effect on firm distress** | **Not identified.** Certificates observed, tenancies not; landlord vs occupier unobservable; the F/G collapse is equally consistent with compliance, non-lodgement, or re-assessment. Descriptive break reported instead. | Tenancy/lease data (not open); VOA occupancy. `BLOCKERS.md` §3, §5. |
| **Balance-sheet covariates (turnover, employees, net assets, leverage)** | **Not computed.** Only two single-month accounts files exist locally; overlap with the primary sample is 6,709 firms (**4.47%**). Size proxied by EPC floor area (100% coverage). | Full ~110 GiB iXBRL corpus: ~20 h laptop or ~£5 to 20 cloud, `SCALE-PLAN.md` §1. `BLOCKERS.md` §6. |
| **Match precision as a rate** | **Not quantified.** 50-pair audit samples per tier are exported and were inspected qualitatively (yielding the floor-mismatch diagnostic), but no scored precision rate is claimed. The floor test gives a lower bound on T2 mismatch (81.88%) and confirms T1 at 0.00%. | Clerical review against an occupancy source (VOA) or manual scoring of a powered sample. `BLOCKERS.md` §3. |
| **Trade-credit / payment-practices channel (RQ3)** | **Not attempted.** The payment-practices reporting dataset was not retrieved in this build. | Retrieve the Payment Practices Reporting dataset (open). |
| **UPRN-based matching** | **Impossible with open data.** CH publishes no UPRN; AddressBase is licensed. 90.31% of certificates carry a UPRN that has no company-side counterpart. | AddressBase Premium licence, or a CH UPRN field that does not exist. `BLOCKERS.md` §2. |
| **Band G precision / stability** | Imprecise (2,332 firms, 31 events; M1 OR 1.55, premises-clustered CI 0.98 to 2.45, p = 0.059, includes 1) **and unstable**: its converged path across the exclusion threshold swings (0.83 → 3.32 on the Rev 1 spec, p = 6e-27). Now reported in the band tables and Figure 4c, not omitted. | Nothing available: G is 2.5% of premises. Report as imprecise and unstable, not as part of the monotone gradient. |
| **Northern Ireland / Scotland premises** | Out of scope of the register used (England & Wales non-domestic EPC). Scottish EPCs are a separate register. | Scottish EPC register + NI EPC register. |

---

## 7. Reproduction

```bash
python3 -m venv .venv && ./.venv/bin/pip install -r requirements.txt
.venv/bin/python code/01_parse_epc.py
.venv/bin/python code/02_match.py
.venv/bin/python code/03_analysis.py
.venv/bin/python code/04_figures.py
```

Derived artefacts (gitignored; ~580 MB): `ch_addresses.parquet` (301 MB),
`regoffice_concentration.parquet` (94 MB), `epc_certificates.parquet` (77 MB),
`epc_premises.parquet` (57 MB), `analysis_sample.parquet` (33 MB),
`epc_company_matches.parquet` (20 MB).

Normalisation rules are versioned (`common.RULE_VERSION`,
currently `2026-07-16.4-ch-admin-sic-codes`) and written into the parquet
metadata; a cache built by an older rule is rebuilt rather than silently reused.
