# UK-1 — RESULTS

**Paper:** *Efficient Premises, Resilient Firms? Energy Performance and SME Distress in the Universe of UK Companies*
**Stage gate:** G2 (results-real) · run 2026-07-16 · every number below was computed on this machine by the command shown.

Environment: `.venv` (Python 3.13.11), `requirements.txt` pinned.
Full pipeline:

```bash
.venv/bin/python code/01_parse_epc.py      # EPC register -> parquet          (~22 s)
.venv/bin/python code/02_match.py          # reg-office concentration + match (~1 m 48 s)
.venv/bin/python code/03_analysis.py       # linkage, descriptives, models    (~4 m 30 s)
.venv/bin/python code/04_figures.py        # Figures 1-4                      (~25 s)
```

Machine-readable outputs (every figure in this document is drawn from them):
`data/processed/01_epc_stats.json`, `02_match_stats.json`, `03_analysis_stats.json`.

> **Headline.** The EPC×Companies House join is dominated by a measurement
> problem, not a data-availability problem. 60.54% of UK companies register at
> an address shared with at least one other company, and one address hosts
> **75,522** of them. Matching EPC premises to registered offices without
> excluding those addresses **inverts** the efficiency–distress gradient. With
> them excluded, firms at F-rated premises show **2.04×** the odds of an open
> insolvency process relative to band C (95% CI 1.39–3.01), with a monotone
> A→F gradient. That estimate is an **association among survivors**, not a
> hazard: the register carries no dissolved companies, so the survival design
> the paper was specified around is **not identified** with the data in hand.

---

## 1. EPC register parsed — `code/01_parse_epc.py`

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
| — | raw rows, `certificates-{2012..2026}.csv` | — | **1,302,387** |
| D1 | duplicate `certificate_number` → keep latest `lodgement_datetime` | **0** | 1,302,387 |
| D2 | duplicate premises × `inspection_date` → keep latest `lodgement_datetime` (collapses re-issues and clerical re-lodgements of the *same* assessment) | **67,017** | **1,235,370** |
| D3 | *nothing further collapsed* — two certificates for one premises on **different** inspection dates are two observations by design | 0 | 1,235,370 |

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

**Floor area by band (m², median | mean)** — worse-rated premises are smaller:
A 372 | 1,777 · A+ 512 | 2,096 · B 226 | 916 · C 188 | 605 · D 176 | 497 ·
E 159 | 430 · F 160 | 424 · G 134 | 377.

---

## 2. The central identification problem — `code/02_match.py`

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
   Street. Filers instead write "C/O" into the address text — 2.7811% of
   companies, six times more, still far too few to identify agents. **Agent
   status must be inferred from concentration, not from a field.**
2. **String-level concentration understates the truth.** The same building
   appears as `71 75 SHELTON ST COVENT GARDEN` (75,522) *and*
   `71 75 SHELTON ST` (11,849). Postcode-level concentration (max 88,424 in
   WC2H 9JQ) is the better measure of true building-level hosting; the
   address-key figures below are therefore **conservative**.

**Exclusion-rule sensitivity — share of all companies at addresses hosting > N:**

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
this join** — Companies House publishes no UPRN and no open UPRN↔company
crosswalk exists (AddressBase is licensed); UPRN serves premises identity only.

| Tier | Rule | Pairs | Distinct premises | % of 985,274 matchable | Distinct companies | % of 5,734,779 register |
|---|---|---:|---:|---:|---:|---:|
| **T1 exact** | normalised address strings identical | 485,517 | **109,183** | **11.0815%** | **485,112** | **8.4591%** |
| T2 number | same street number + ≥1 shared alphabetic token | 1,815,202 | 134,412 | 13.6421% | 868,338 | 15.1416% |
| T1 ∪ T2 | — | 2,300,719 | 224,487 | 22.7842% | 1,298,385 | 22.6405% |
| *(bound)* | premises whose postcode hosts ≥1 company | — | 846,253 | 85.8901% | — | — |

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

Multiplicity: a matched premises hosts a mean of 8.31 companies (median 1, max
30,610; 55.88% host exactly 1). A matched company maps to a mean 1.57 premises
(max 72; 79.74% map to 1).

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

Estimation sample after requiring band, SIC, floor area and age: **148,594**.

### 2.4 The matched sample is selected — characterised, not assumed away (task 3c)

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

**Sector composition (% of group) — the selection is systematic:**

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
premises. Professional services and IT — which use accountants' addresses or
operate from home — are systematically under-represented. It is also younger
(median 5.00 vs 5.86 years), more micro-entity (33.12% vs 32.43%), less dormant
(7.16% vs 11.42%) and less likely to file full accounts (1.31% vs 1.51%).

**Every estimate below is conditional on this selection.** The paper's estimand
is the efficiency–distress gradient among owner-occupied, premises-based small
firms, not among UK companies at large.

**A bug worth recording.** SIC 99999 is Companies House's *"Dormant Company"*
placeholder, which maps by division to section U ("Extraterritorial
organisations"); 98000 "Residents property management" maps to section T
("Household employers"). Mapping them by division mislabels 38k+ dormant shells
and ~59k flat-management companies. `common.py` now returns explicit
`DORMANT` / `RES_PM` / `NONTRADE` categories instead (`CH_ADMIN_SIC`). Real
extraterritorial bodies (99000) number 248.

---

## 3. Insolvency linkage and the observation window — `code/03_analysis.py`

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
   2022–2024; **both CVL notice types cover 2023 only**. CVL is the modal SME
   insolvency route, so a 2022–2024 hazard using all event types would show
   mechanically near-zero CVL hazard in 2022 and 2024. Two internally
   consistent windows are therefore used: **A** = 2023, all four event types;
   **B** = 2022–2024, winding-up + administration only.
2. **The register carries no dissolved companies.** `dissolution_date` is
   populated for **0 of 5,734,779** rows and no "Dissolved" status exists. The
   snapshot is the **only** source of registered addresses, and the address is
   the only way to link an EPC premises to a company. Therefore **every firm
   dissolved before 2026-07-01 is structurally absent from both the risk set
   and the event count.** Firms that failed in 2022–2024 and completed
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
(`_shared-infrastructure/BLOCKERS.md` §5 — Companies House publishes no historic
Basic snapshot) or the CH filing-history/streaming API. See `BLOCKERS.md` §1.

**Consequence for the paper:** the specified discrete-time hazard / survival
model is **reported as not identified**. What *is* identified is a
cross-sectional association between premises efficiency and an **open
insolvency process** on the 2026 register, conditional on covariates and on the
sample selection of §2.4.

### 3.3 Class imbalance (task 5) — insolvency is a rare event

| Outcome | n | Events | Rate | Ratio |
|---|---:|---:|---:|---|
| open insolvency (register status, 2026-07-01) | 150,018 | 1,332 | **0.888%** | 1 in 113 |
| open insolvency, strict (terminal only) | 150,018 | 1,247 | 0.831% | 1 in 120 |
| Gazette winding-up/admin 2022–2024 | 150,018 | 263 | 0.175% | 1 in 570 |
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
| A | 2,835 | 20 | 0.706% |
| B | 27,219 | 213 | 0.783% |
| C | 55,176 | 422 | 0.765% |
| D | 40,797 | 396 | 0.971% |
| E | 19,383 | 215 | 1.109% |
| **F** | 2,175 | 35 | **1.609%** |
| G | 2,332 | 31 | 1.329% |

### 4.2 The core question (task 5) — M1

Logit; reference band **C**; controls SIC section, log floor area (m²), firm age
(years), postcode area (105 levels). Band **A+ pooled into A** (101 firms, 0
events ⇒ perfect separation). Levels with <100 observations or zero events are
pooled to `OTHER` by a pre-specified rule (`_pool_levels`), the standard
fixed-effects treatment of no-variation groups; without it the optimiser
diverges and **no coefficient is reportable**. Fitted by IRLS; convergence is
asserted and non-converged models are withheld.

**M1 — open insolvency, primary sample. n = 148,594; 1,131 events; pseudo-R² = 0.1075.**

| Term | Odds ratio | 95% CI | p |
|---|---:|---|---:|
| band A | **0.527** | 0.327 – 0.851 | 0.0087 |
| band B | 0.928 | 0.774 – 1.113 | 0.423 |
| band C | *reference* | | |
| band D | **1.231** | 1.057 – 1.434 | 0.0075 |
| band E | **1.404** | 1.170 – 1.686 | 0.00027 |
| **band F** | **2.042** | **1.385 – 3.009** | **0.00031** |
| band G | 1.337 | 0.843 – 2.121 | 0.218 |
| log floor area (m²) | 1.272 | 1.212 – 1.335 | 2.8e-22 |
| age (years) | 1.039 | 1.036 – 1.042 | 8.8e-143 |

**The gradient is monotone from A to F.** Band G is imprecise (2,332 firms, 31
events) and not distinguishable from C. Larger and older firms are more likely
to be in an open insolvency process — consistent with larger/older firms taking
longer to liquidate, which is exactly the survivorship channel of §3.2.

Robustness (full output in `03_analysis_stats.json` → `models`):

| Model | band A | band D | band E | band F |
|---|---:|---:|---:|---:|
| M1 open insolvency, primary | 0.527 | 1.231 | 1.404 | 2.042 |
| M1s strict (terminal insolvency only), n=148,594, 1,048 ev. | 0.405 | 1.208 | 1.385 | 2.009 |
| M4b excluding dormant/non-trading shells, n=146,564, 1,113 ev. | 0.507 | 1.210 | 1.390 | 2.041 |
| M5 + sector energy intensity (no section FE), n=145,567 | 0.574 | 1.224 | 1.443 | 2.133 |
| M6 with band × intensity interactions, n=145,567 | 0.505 | 1.213 | 1.398 | 2.066 |

### 4.3 The identification problem, quantified as a result — M4

**M4 — the identical model on all T1 matches, with no concentration filter.
n = 476,437; 10,625 events (2.230%, ~3× the primary rate).**

| Term | Odds ratio | 95% CI | p |
|---|---:|---|---:|
| **band A** | **2.621** | 2.369 – 2.899 | 4.5e-78 |
| band B | 1.866 | 1.760 – 1.978 | 2.3e-97 |
| band D | 1.480 | 1.399 – 1.566 | 3.2e-42 |
| band E | 1.154 | 1.068 – 1.247 | 0.00028 |
| **band F** | **0.625** | 0.488 – 0.802 | 0.00021 |
| band G | 1.564 | 1.278 – 1.916 | 1.5e-05 |

**The gradient inverts.** Without the exclusion rule, band A premises appear
*2.6× more* insolvency-prone than band C and band F *less* so — the opposite of
M1, at overwhelming significance. Agent offices are large, modern, well-rated
(A/B) buildings hosting tens of thousands of shell and dormant companies with
high insolvency rates. **Any study that joins EPC to Companies House on address
without measuring registered-office concentration will recover this artefact
and report it as an energy-efficiency effect.** This is the paper's central
methodological contribution.

**Threshold sensitivity** (`threshold_sensitivity_band_gradient`):

| N (drop addresses hosting > N) | n | Events | Rate | band A OR | band F OR |
|---|---:|---:|---:|---:|---:|
| 1 | 70,392 | 500 | 0.710% | 0.485 | 1.879 |
| 2 | 108,117 | 775 | 0.717% | 0.415 | 1.695 |
| 3 | 128,102 | 927 | 0.724% | 0.506 | 1.619 |
| **5** | **148,594** | **1,131** | **0.761%** | **0.527** | **2.042** |
| 10 | 172,233 | 1,405 | 0.816% | 0.844 | 1.729 |
| 25 | 203,268 | 1,827 | 0.899% | 0.906 | 1.328 |
| 50 | 236,820 | 2,399 | 1.013% | 0.751 | 1.148 |
| 100 | 283,972 | 3,358 | 1.183% | 0.790 | 1.052 |
| **no filter** | **476,437** | **10,625** | **2.230%** | **2.621** | **0.625** |

The gradient is stable and monotone for N ≤ 5, attenuates steadily as agent
addresses are admitted, and inverts entirely without the rule. **N ≤ 5 is not a
tuned choice**: any N ≤ 10 gives the same qualitative answer, and the
attenuation is monotone in N, exactly as contamination predicts.

### 4.4 Gazette-event outcomes — null, and underpowered

**M2 — Gazette notice 2023 (window A, all event types). n = 148,594; 112 events.**
No band coefficient approaches significance (band E OR 1.223, p = 0.480; band F
OR 0.648, p = 0.669). **M3 — winding-up/admin 2022–2024 (window B). n = 148,594;
261 events.** Likewise null (band E OR 1.038, p = 0.847).

These are honest nulls on ~113 and ~263 events after survivorship attrition, not
evidence against the M1 association. In both, log floor area and age remain
significant, confirming the models are estimating something.

### 4.5 The 2022–23 energy shock — NOT IDENTIFIED

The specified design (efficiency × sector energy intensity, diff-in-diff around
the shock) **cannot be estimated**: the Gazette sample begins **2022-01-01** and
the energy shock began in 2021 Q4. **There is no pre-shock period in the data**,
so there is no pre-trend and no difference to difference. Extending the Gazette
pull back to ~2015 is costed at 3–6 overnight windows in
`_shared-infrastructure/docs/SCALE-PLAN.md` §3.

What *is* computable is a cross-sectional association, using ONS energy
intensity by SIC section (2019, TJ per £m; UK-8 artefact, 20 sections; 97.03%
of the primary sample carries an intensity value):

- **M5** (no section FE, so the main effect is identified; n = 145,567):
  `log_intensity` OR **1.087** (95% CI 1.033–1.144, p = 0.00125). Firms in more
  energy-intensive sectors are more likely to be in an open insolvency
  process. Sector
  composition is **not** absorbed here; with 20 sections there are too few
  clusters to cluster standard errors on, so this is indicative only.
- **M6** (section FE retained; intensity is a section-level regressor and is
  therefore **collinear with section FE**, so its main effect is absorbed and
  deliberately omitted; n = 145,567): all six band × intensity interactions are
  null (band F × intensity OR 0.921, p = 0.621; band E × 1.084, p = 0.311).
  **No evidence that the efficiency–distress gradient is steeper in
  energy-intensive sectors.**

An earlier specification that included both `log_intensity` and section FE
returned z = 0.00 with CI [0, ∞] — the collinearity signature. It was diagnosed
and removed rather than reported.

### 4.6 Non-domestic MEES — descriptive break, design not identified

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

---

## 5. Figures

All 300 dpi, Okabe-Ito colour-blind-safe palette, SI units, produced by
`.venv/bin/python code/04_figures.py`. Captions are self-contained.

**`figures/Figure_1_matching_funnel.png`**
> **Figure 1. Matching funnel: EPC non-domestic premises to Companies House firms.**
> Real N surviving each stage. Panel A, premises side: 1,302,387 certificates
> lodged 2012–2026 → 1,235,370 after deduplication to premises × certificate-date
> → 985,276 distinct premises → 985,274 with a usable postcode and address →
> 109,183 (11.1%) matched to at least one company on an exact normalised address
> → 101,567 (10.3%) surviving the registered-office concentration filter. Panel
> B, firm side: 5,734,779 companies on the 2026-07-01 register → 5,633,517
> (98.2%) with a usable address → 485,112 (8.5%) matched to an EPC premises →
> 150,018 (2.6%) in the primary sample (address hosting ≤5 companies) → 148,594
> in the estimation sample. Percentages are of each panel's first row.

**`figures/Figure_2_band_by_sector.png`**
> **Figure 2. EPC asset-rating band composition by SIC section**, primary matched
> sample (exact address match; registered address hosting ≤5 companies).
> Horizontal bars give the within-section percentage of matched premises in each
> band A–G; sections are ordered by combined D–G share (worst-rated first) and
> those with fewer than 500 matched premises are omitted. n per section in the
> label. Companies House administrative SIC codes are shown as their own
> categories (Dormant 99999; Residents property management 98000; Non-trading
> 74990) rather than forced into the SIC 2007 section they map to by division.

**`figures/Figure_3_regoffice_concentration.png`**
> **Figure 3. The registered-office problem: Companies House records an agent's
> address, not the trading premises.** (a) Complementary CDF of companies per
> registered address (log–log), over 2,732,427 distinct addresses holding
> 5,633,517 companies; the distribution is extreme-tailed, maximum 75,522 at one
> address; dashed line marks the N=5 exclusion rule. (b) Share of all companies
> sitting at addresses hosting more than N companies: 60.5% share with at least
> one other firm, 40.9% at addresses hosting >5, 23.0% at addresses hosting >100.
> (c) The twelve largest hosting addresses, all formation-agent or
> registered-office-service premises. Because one building can appear under
> several normalised strings (71–75 Shelton Street appears twice), these are
> conservative; postcode-level concentration reaches 88,424 companies in
> WC2H 9JQ.

**`figures/Figure_4_insolvency_by_band.png`**
> **Figure 4. Open insolvency by EPC asset-rating band** (association among
> survivors, not a hazard: see §3.2). (a) Unadjusted share of primary-sample
> firms in an open insolvency process on the 2026-07-01 register, by band, with
> Wilson 95% intervals and n per band. (b) Adjusted odds ratios versus band C
> from M1 (logit, n=148,594, 1,131 events; controls SIC section, log floor area,
> age, postcode area), 95% CIs, log scale: monotone A→F, band F 2.04
> (1.39–3.01). (c) Sensitivity to the exclusion rule: band A and band F odds
> ratios as the threshold N is relaxed from 1 to no filter. The gradient is
> stable for N≤5, attenuates monotonically as agent addresses are admitted, and
> inverts entirely without the filter (band A 2.62, band F 0.63).

---

## 6. What could NOT be computed

| Item | Status | What would unblock it |
|---|---|---|
| **Firm-level survival / discrete-time hazard** | **Not identified.** The register carries 0 dissolved companies, and it is the only source of addresses. Risk set and events are both conditioned on survival to 2026-07-01; link rates differ 79.5% (winding-up) vs 31.5% (CVL), so the selection is non-random. | Monthly Basic snapshots accumulated from now on, or CH filing-history/streaming API. `BLOCKERS.md` §1. |
| **2022–23 energy-shock diff-in-diff** | **Not identified — no pre-period.** Gazette sample starts 2022-01-01; the shock began 2021 Q4. | Gazette pull back to ~2015: 3–6 overnight fair-use windows, `SCALE-PLAN.md` §3. `BLOCKERS.md` §4. |
| **MEES 2018/2023 causal effect on firm distress** | **Not identified.** Certificates observed, tenancies not; landlord vs occupier unobservable; the F/G collapse is equally consistent with compliance, non-lodgement, or re-assessment. Descriptive break reported instead. | Tenancy/lease data (not open); VOA occupancy. `BLOCKERS.md` §3, §5. |
| **Balance-sheet covariates (turnover, employees, net assets, leverage)** | **Not computed.** Only two single-month accounts files exist locally; overlap with the primary sample is 6,709 firms (**4.47%**). Size proxied by EPC floor area (100% coverage). | Full ~110 GiB iXBRL corpus: ~20 h laptop or ~£5–20 cloud, `SCALE-PLAN.md` §1. `BLOCKERS.md` §6. |
| **Match precision as a rate** | **Not quantified.** 50-pair audit samples per tier are exported and were inspected qualitatively (yielding the floor-mismatch diagnostic), but no scored precision rate is claimed. The floor test gives a lower bound on T2 mismatch (81.88%) and confirms T1 at 0.00%. | Clerical review against an occupancy source (VOA) or manual scoring of a powered sample. `BLOCKERS.md` §3. |
| **Trade-credit / payment-practices channel (RQ3)** | **Not attempted.** The payment-practices reporting dataset was not retrieved in this build. | Retrieve the Payment Practices Reporting dataset (open). |
| **UPRN-based matching** | **Impossible with open data.** CH publishes no UPRN; AddressBase is licensed. 90.31% of certificates carry a UPRN that has no company-side counterpart. | AddressBase Premium licence, or a CH UPRN field that does not exist. `BLOCKERS.md` §2. |
| **Band G precision** | Estimated but imprecise (2,332 firms, 31 events; OR 1.337, CI 0.843–2.121). Not distinguishable from band C. | Nothing available: G is 2.5% of premises. Report as imprecise. |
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
