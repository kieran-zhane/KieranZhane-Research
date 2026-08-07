# UK-1a: the registered-office artefact in firm-to-premises address linkage

**Status: G5 revision with adversarial-protocol v2 repairs applied (2026-08-07).**
**Target:** Data & Policy (Cambridge University Press).

> Formerly **UK-1** ("Efficient Premises, Resilient Firms?"). Split into UK-1a (this paper)
> and [UK-1b](../UK01b-premises-survival/) (the survival question, blocked until the
> snapshot panel matures, roughly 2027 to 2028) on 16 July 2026. The original question is
> not identifiable from data that exists today; the artefact discovered while trying to
> answer it is a stronger and immediately publishable contribution.

## The finding

Join 1.3M non-domestic EPC certificates to 5.7M Companies House records on address, regress
open insolvency on the premises energy-efficiency band, and the point estimate comes out
**wrong-signed**.

| Model | Band A | Band F | |
|---|---|---|---|
| **M4** naive address join, no concentration filter | 2.518 | 0.643 | gradient inverted; no band term significant under address clustering (band A p = 0.092) |
| **M1** identical model, addresses hosting at most 5 firms | 0.466 | 2.034 | gradient runs A to F at the endpoints; band F p = 3.4e-4 clustered |

Odds ratios for open insolvency against band C. The filter is the only difference between
the two rows. Both rows carry premises-clustered inference; the iid p-values the naive model
returns (band A 1.5e-73) are an artefact of treating firms at one address as independent.

**Any study joining a firm register to premises data on address, without measuring
registered-office concentration, recovers this artefact, and with iid standard errors
reports it as a real effect.** This is not an energy result. It generalises to every
administrative join of this shape.

## Why it happens

Companies House records the **registered office**, which for many firms is an accountant's or
agent's address, not the premises they occupy.

- 5,633,517 companies over **2,732,427** addresses; **max 75,522 companies at one address**
  (71 to 75 Shelton Street, Covent Garden).
- The asymmetry is the mechanism: **81.36% of addresses host one company, but only 39.46% of
  companies sit at such an address.** Address-level intuition misleads; firm-level exposure is
  what matters.
- **Matching selects *for* agents**: the median T1-matched firm sits at an address shared with
  51 other companies, against a register median of one other.
- The inversion is carried by mid-sized addresses whose *other* residents are already in an
  insolvency process. A leave-self-out screen, defined only on co-registrants and never on a
  firm's own status, moves M4 band A from **2.518 to 0.703**; an event-matched removal of the
  same 8,881 firms and 7,760 events from unflagged addresses moves it to **between 2.774 and
  2.789** over twenty draws. Company
  law explains such addresses by the migration of a failed company's registered office to its
  appointed office-holder; a single register snapshot cannot measure that direction, and the
  paper does not claim to.
- Band A is nowhere individually significant under address clustering across that sweep. The
  channel rests on point estimates against a matched placebo, not on interval separation.

## Measurement findings a referee would hit first

- **`CareOf` is useless as an agent flag**: populated for 0.45% of companies, and for **1 of the
  75,522** at Shelton Street. Filers write "C/O" into address text (2.78%). Agent status must be
  inferred from concentration, not read from a field.
- **String concentration understates**: the same building appears under multiple normalised
  strings; the postcode-level maximum is **88,424**. Reported figures are conservative. The
  postcode-plus-primary-number refilter is run and leaves band F at 1.906 (1.243 to 2.922).
- **Postcode+number matching (T2) rejected on evidence**: of pairs where both sides name a floor,
  **81.88% name different floors** (T1: 0.00%). It matches firms to space they do not occupy.

## The estimand, stated honestly

Primary sample (T1 exact and at most 5 firms per address): **150,018 firms, all 1,332 events
retained** (missing SIC enters as an explicit category rather than deleting the firms). T1
matches 109,183 premises (11.08%) and 485,112 companies (8.46%). Composition shifts sharply
against the register: Accommodation & food **5.48% to 20.29%**, Wholesale/retail **13.70% to
22.50%**; Professional/scientific **11.74% to 5.36%**, IT **8.59% to 3.20%**.

**These are shops, pubs and restaurants, premises-based owner-operated small firms, not UK
companies at large.** The paper's estimand is that population, and says so.

## What is NOT identified (and is not claimed)

- **Survival/hazard**: `dissolution_date` populated for **0 of 5,734,779** rows; the register
  drops dissolved firms, so risk set and events are both conditioned on survival to 2026-07-01.
  See [UK-1b](../UK01b-premises-survival/); snapshot capture started 2026-07.
- **Energy-shock DiD**: the Gazette window opens 2022-01; the shock began 2021 Q4. No pre-period
  exists. Cross-sectional only (intensity OR 1.087; band-by-intensity interactions null, and
  underpowered: the minimum detectable band F interaction is 1.633).
- **MEES**: F/G share of let certificates collapses 10.41% to 3.61% across April 2018, but this
  is mechanically consistent with compliance itself; tenancies and landlord/occupier status are
  unobservable. Descriptive only.
- **The institutional label on the flagged addresses**: no occupier field exists on either side
  of the join, so nothing here certifies who occupies them.

## Data

| Source | Detail |
|---|---|
| Non-domestic EPC register | `02-datasets/data/raw/epc-non-domestic-csv/`: 1,302,387 certificates, 1,235,370 after re-issue dedup, **985,276 premises**. `asset_rating_band` 100%, `floor_area` 100%, postcode 99.999%, UPRN 90.31%. |
| Companies House | `_shared-infrastructure/companies_basic.parquet`: 5,734,779 companies. Note: this shared file carries no normalised address key and no concentration measure, so UK-1a re-reads the raw CSV. No other paper's screen can be assumed to come from it. |
| Gazette insolvencies | `_shared-infrastructure/gazette_events_sample.parquet`: 2022 to 2024 |

Raw payloads are read in place; never copied, never committed.

## Pipeline

```
code/01_parse_epc.py   # register to premises (unit: premises x certificate-date)
code/02_match.py       # T1/T2 matching, concentration measurement, selection diagnostics
code/03_analysis.py    # M1 (filtered) vs M4 (naive), and the rest
code/04_figures.py     # Figure_1 matching funnel (real N per stage) to Figure_5
code/v2/               # adversarial protocol v2 attacks A1 to A9
```

Rebuilds clean from scratch in **5m51s**. Every number in [`RESULTS.md`](RESULTS.md) carries its
producing command. Limits in [`BLOCKERS.md`](BLOCKERS.md); provenance in
[`data/raw/MANIFEST.md`](data/raw/MANIFEST.md). The v2 attack register, run log and adjudication
are in [`attacks/`](attacks/).

**Manuscript build is one step.** The shared converter now raises the citation markers itself,
so the separate post-build pass this README used to require is no longer part of the build:

```
python _shared-tools/md_to_docx.py manuscript/MANUSCRIPT.md manuscript/UK01a.docx
```

Its self-check must report **58 in-text citation group(s) superscripted** against 46 reference
entries; anything else means the markers were dropped or over-applied, and the .docx is not
submittable. `manuscript/_superscript_citations.py` is retained only as the standalone fallback
for a converter that lacks the pass; it refuses to run on a document that already carries
superscript runs, so it cannot double-apply to a current build.

## Bugs found and fixed (material enough to report in the paper)

- SIC **99999 = "Dormant Company"** mapped to section U, labelling 38k shells "Extraterritorial
  organisations"; 98000 to "Household employers". Now explicit `DORMANT`/`RES_PM`/`NONTRADE`.
- **Separation** (band A+: 101 firms, 0 events) caused **5 of 7 models to silently report
  non-converged coefficients**. Diagnosed, pooled, refitted by IRLS; `fit_logit` now **withholds
  coefficients from any non-converged model**.
- Energy intensity collinear with section FE (z = 0.00, CI [0, inf]): respecified.
- Verification caught two hand-transcription errors in RESULTS.md; all values now regenerated
  from JSON (0 discrepancies).

## Withdrawn claims (do not reinstate)

Superseded material is kept as history in `RESULTS.md` and must not be quoted as current:

- The Rev 1 story that agent offices are well-rated A/B buildings full of high-insolvency
  shells. Falsified: the A/B tilt is 3.4 pp and the event-rate curve is an inverted U.
- The Rev 1 headline numbers (M4 band A 2.62, M1 0.53, "p < 1e-77") and the
  listwise-deletion estimation sample of 148,594. Both superseded.
- "Attenuation is monotone in the concentration threshold and stable at N at most 5."
  False as stated: band A attenuates toward one and then jumps when hub addresses enter.
- The three-address decomposition (removing 3 addresses of 2.7M moves band A 2.518 to 0.522).
  Arithmetically correct, but the candidate list was hand-selected on the outcome and on the
  coefficient it was used to move. Replaced by the leave-self-out screen and its placebo.
- "The M6 null points away from an energy-operating-cost channel." The null is underpowered
  (minimum detectable interaction 1.633) and carries no such implication.

## Highest-value next acquisition

The **VOA rating list** would let matches be *scored* rather than bounded, sharpening this paper
and de-risking UK-1b.
