# UK-7: Cannibalisation and credit in the UK renewables fleet

Target journal: Energy Economics (ladder: then Energy Policy, then Quantitative Finance)
Status: submission-ready, G5 complete, Revision 3

The paper measures capture-price erosion for Contracts for Difference wind and solar, with the offshore wind capture ratio falling from around 1.00 to 1.02 in 2017-18 to 0.88 to 0.92 by 2024-26, and quantifies the Allocation Round 3 deferral premium from real half-hourly metered output at 40.5 million pounds, bounded between 40.5 and 66.4 million pounds depending on one stated attribution assumption, two orders of magnitude below a referee's speculative guess. A price-base correction, since Allocation Round 7 strikes were silently mixed 2012-real and 2024-real in the original construction, shows that only offshore wind genuinely re-rates after Allocation Round 4; onshore wind is flat and solar declines. The paper was retitled and requantified per the red team's resolution to either measure credit risk or stop claiming it: it measures revenue risk and computes the option value, and does not claim credit outcomes it never estimated.

This folder holds copies only. The workspace at [`05-paper-workspaces/UK07-renewables-spv-credit/`](../../../05-paper-workspaces/UK07-renewables-spv-credit/) is the source of truth for the pipeline, data, code, and full manuscript history.

---

**Note added 7 August 2026 (revision programme batch 1, record keeper pass).** The paragraph above predates batch 1 of the structured revision programme (`00-strategy/REVISION-PROGRESS.md`) and is left in place as the original record rather than rewritten. The headline premium it states is now superseded.

The Allocation Round 3 deferral premium is corrected from the 40.5 million pounds stated above to 80.9633 million pounds. `code/02_clean.py` line 167 was halving the raw B1610 quantity on the premise that it is measured in MW; the raw file's own values show it is MWh per settlement period (Seagreen's plant-level maximum sits at 0.9977 of the half-hour energy cap implied by its nameplate capacity, with zero settlement periods exceeding that cap across four years). Independent recomputation from the raw file reproduces the published figure to eight decimal places under the halving, and the doubled figure without it. The full derived envelope runs from 0 to 242.28 million pounds; the published 40.5 to 66.4 million pound bound covers only 14.9 per cent of admissible cells.

Target journal is unchanged, Energy Economics, though the strengthened figure reopens a journal ladder decision that this pass did not make. Gate green, 8 of 8 checks. Full detail in `00-strategy/REVISION-PROGRESS.md`.
