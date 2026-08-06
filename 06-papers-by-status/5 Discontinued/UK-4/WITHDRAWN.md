# UK-4 — WITHDRAWN (17 July 2026)

**Decision:** stood down. Not submitted in any form.

## Why

The causal paper does not survive, and there is no strong residual to rebuild around.
All three identification strategies fail a joint pre-trend test:

- MEES 2018/2020 event studies: F = 8.4 / 8.0
- Naive 2026-announcement DiD: F = 5.84 (p = 9.6e-15)
- The triple-difference (D-share × PRS-share × post) the referees demanded as the
  correct design off the mandate's actual margin: **F(24) = 7.62 (p = 4.7e-20)**

The headline credit-allocation fact had already died under a house-price control from the
paper's own panel (β_D −0.140 → −0.035, p = 0.16; −0.017 under full controls): it was
cheaper houses in the North, not credit rationing. UK Finance data was dropped (reuse terms
unconfirmable, series discontinued 2021Q4). Two of the four original facts (the rural /
deprivation geography) are already published by Buyuklieva et al. (2024, *Frontiers in
Sustainability*) and ONS.

The one clean survivor — owner-occupied stock is more D-or-below (65.3%) than private-rented
(58.3%), so the 2030 mandate binds the *better-rated* half of the low-efficiency stock —
partly replicates the same two prior works, so it cannot carry a paper on its own.

Full reasoning: [`../ADJUDICATIONS.md`](../ADJUDICATIONS.md) §A12.

## What is preserved

The pipeline, the lean EPC aggregate (`data/processed/epc_la_year_band_tenure.csv`), and the
tenure-resolved apparatus are retained and reproducible. If a cleaner shock or non-public
property-level panel data becomes available, the tenure-incidence descriptive and the
apparatus are a starting point — but this is not a parked paper with a clock (unlike UK-1b);
it is stood down.

## Reusable assets for the rest of the programme

- `code/00_epc_aggregate.py` — streams the 23.5M-certificate register to a 5 MB LA × year ×
  band × tenure table in ~71 s. Useful to any paper needing EPC composition.
- The tenure-incidence fact is a citable descriptive result if a survivor paper wants it.
