# UK-1a — Address Matching Inverts Effects in Firm-Level Administrative Panels

**Status: G2 (results-real)** — pipeline complete, manuscript in progress.
**Target:** Energy Economics → Journal of Business & Economic Statistics → Data & Policy
(short-form fallback: Economics Letters)

> Formerly **UK-1** ("Efficient Premises, Resilient Firms?"). Split into UK-1a (this paper,
> publishable now) and [UK-1b](../UK01b-premises-survival/) (the survival question, blocked
> until the snapshot panel matures, ~2027–28) on 16 July 2026. The original question is not
> identifiable from data that exists today; the artefact discovered while trying to answer it
> is a stronger and immediately publishable contribution.

## The finding

Join 1.3M non-domestic EPC certificates to 5.7M Companies House records on address, regress
insolvency on premises energy-efficiency band, and you get a clean, significant,
**wrong-signed** result.

| Model | Band A | Band F | |
|---|---|---|---|
| **M4** — naive address join, no concentration filter | **2.62** | **0.63** | gradient **inverted**, p < 1e-77 |
| **M1** — identical model, addresses hosting ≤5 firms | **0.53** | **2.04** | gradient monotone A→F |

Odds ratios for open insolvency. The filter is the only difference between the two rows.

**Any study joining a firm register to premises data on address, without measuring
registered-office concentration, recovers this artefact and reports it as a real effect.**
This is not an energy result. It generalises to every administrative join of this shape.

## Why it happens

Companies House records the **registered office**, which for most firms is an accountant's or
agent's address, not the premises they occupy.

- 5,633,517 companies over **2,732,427** addresses; **max 75,522 companies at one address**
  (71–75 Shelton Street, Covent Garden).
- The asymmetry is the mechanism: **81.36% of addresses host one company, but only 39.46% of
  companies sit at such an address.** Address-level intuition misleads; firm-level exposure is
  what matters.
- **Matching selects *for* agents**: the median T1-matched firm sits at an address shared with
  **52** companies, against a register median of **2**.
- Attenuation is monotone in the concentration threshold and stable at N ≤ 5.

## Measurement findings a referee would hit first

- **`CareOf` is useless as an agent flag**: populated for 0.45% of companies, and for **1 of the
  75,522** at Shelton Street. Filers write "C/O" into address text (2.78%). Agent status must be
  inferred from concentration, not read from a field.
- **String concentration understates**: the same building appears under multiple normalised
  strings; the postcode-level maximum is **88,424**. Reported figures are conservative.
- **Postcode+number matching (T2) rejected on evidence**: of pairs where both sides name a floor,
  **81.88% name different floors** (T1: 0.00%). It matches firms to space they do not occupy.

## The estimand, stated honestly

Primary sample (T1 exact ∧ ≤5 firms/address): **150,018 firms; n = 148,594 estimated**. T1 matches
109,183 premises (11.08%) and 485,112 companies (8.46%). Composition shifts sharply against the
register: Accommodation & food **5.48% → 20.29%**, Wholesale/retail **13.70% → 22.50%**;
Professional/scientific **11.74% → 5.36%**, IT **8.59% → 3.20%**.

**These are shops, pubs and restaurants — owner-occupied, premises-based small firms, not UK
companies.** The paper's estimand is that population, and says so.

## What is NOT identified (and is not claimed)

- **Survival/hazard** — `dissolution_date` populated for **0 of 5,734,779** rows; the register
  drops dissolved firms, so risk set and events are both conditioned on survival to 2026-07-01.
  → [UK-1b](../UK01b-premises-survival/); snapshot capture started 2026-07.
- **Energy-shock DiD** — the Gazette window opens 2022-01; the shock began 2021 Q4. No pre-period
  exists. Cross-sectional only (intensity OR 1.087; band×intensity interactions null).
- **MEES** — F/G share of let-certificates collapses 10.41% → 3.61% across April 2018, but this is
  mechanically consistent with compliance itself; tenancies and landlord/occupier status are
  unobservable. Descriptive only.

## Data

| Source | Detail |
|---|---|
| Non-domestic EPC register | `02-datasets/data/raw/epc-non-domestic-csv/` — 1,302,387 certificates → 1,235,370 after re-issue dedup → **985,276 premises**. `asset_rating_band` 100%, `floor_area` 100%, postcode 99.999%, UPRN 90.31%. |
| Companies House | `_shared-infrastructure/companies_basic.parquet` — 5,734,779 companies |
| Gazette insolvencies | `_shared-infrastructure/gazette_events_sample.parquet` — 2022–2024 |

Raw payloads are read in place; never copied, never committed.

## Pipeline

```
code/01_parse_epc.py   # register → premises (unit: premises × certificate-date)
code/02_match.py       # T1/T2 matching, concentration measurement, selection diagnostics
code/03_analysis.py    # M1 (filtered) vs M4 (naive), and the rest
code/04_figures.py     # Figure_1 matching funnel (real N per stage) … Figure_4
```

Rebuilds clean from scratch in **5m51s**. Every number in [`RESULTS.md`](RESULTS.md) carries its
producing command. Limits in [`BLOCKERS.md`](BLOCKERS.md); provenance in
[`data/raw/MANIFEST.md`](data/raw/MANIFEST.md).

## Bugs found and fixed (material enough to report in the paper)

- SIC **99999 = "Dormant Company"** mapped to section U, labelling 38k shells "Extraterritorial
  organisations"; 98000 → "Household employers". Now explicit `DORMANT`/`RES_PM`/`NONTRADE`.
- **Separation** (band A+: 101 firms, 0 events) caused **5 of 7 models to silently report
  non-converged coefficients**. Diagnosed, pooled, refitted by IRLS; `fit_logit` now **withholds
  coefficients from any non-converged model**.
- Energy intensity collinear with section FE (z = 0.00, CI [0, ∞]) — respecified.
- Verification caught two hand-transcription errors in RESULTS.md; all values now regenerated
  from JSON (0 discrepancies).

## Highest-value next acquisition

The **VOA rating list** would let matches be *scored* rather than bounded, sharpening this paper
and de-risking UK-1b.
