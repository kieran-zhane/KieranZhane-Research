# Supervisor adjudications

Where independent agents (auditors, reference verifiers, red-team referees) reach
conflicting conclusions, the supervisor resolves the conflict and records it here,
per [`PAPER-PROTOCOL.md`](PAPER-PROTOCOL.md). Agents are not told "who won" without
the evidence; the resolution must be checkable.

---

## A1 — Does BoE SWP 852 (Guin & Korhonen) have a published journal version?

**Date:** 15 July 2026 · **Affects:** UK-4, UK-11, UK-12

**Conflict.** Three independent reference-verification agents disagreed:

| Verifier | Conclusion |
|---|---|
| UK-4 | Published version **exists**: Guin, Korhonen & Moktan (2022), *Economics Letters* 213, 110320 — "abstract states the manuscript's exact claim" |
| UK-11 | Published version **exists**: same article — "abstracts are near-verbatim … Moktan added as third author on publication" |
| UK-12 | **No journal version exists** — "checked across four sources"; keep SWP 852 |

**Supervisor resolution: the published version EXISTS.** UK-12's verifier is
incorrect on this point. Verified independently:

- **BoE SWP 852** (Guin & Korhonen, 2020), *Does energy efficiency predict mortgage
  performance?* — unique micro-level UK residential mortgage dataset; finds mortgages
  against energy-efficient properties are less frequently in payment arrears.
  (SSRN 3532373.)
- ***Economics Letters* 213 (2022), 110320** — Guin, Korhonen & **Moktan**, *Risk
  differentials between green and brown assets?*, DOI `10.1016/j.econlet.2022.110320` —
  same unique micro-level UK dataset, same arrears finding, explicitly robust to
  borrower income and LTV. Indexed on RePEc/EconPapers/EconBiz/ScienceDirect; LSE
  Research Online lists it under Moktan's authorship.

The retitling (working paper → published article) is why a title-based search returns
nothing; this is the likely cause of the false negative.

**Consequence.** The *Economics Letters* article is the primary citation of record for
the arrears finding in **all three papers** (standing journals-over-websites policy).

**Carve-out.** UK-12's verifier separately confirmed, verbatim from the SWP 852 PDF,
a **selection caveat** that UK-12 relies on. Economics Letters articles are ~5 pages,
so working-paper-only material is plausible. Therefore: cite the published article as
the paper of record; SWP 852 may additionally be cited **only** for material that
genuinely appears solely in the working paper, and must be labelled as the
working-paper version when so used.

**Cross-check that agreed.** UK-4 and UK-12 verifiers independently derived the same
correction to the Kaza et al. (*Cityscape*) page range — **279–298** — by different
methods. Adopted.

---

## A2 — Em dashes inside published reference titles

**Date:** 16 July 2026 · **Affects:** all papers · **Raised independently by:** the UK-4,
UK-7, UK-8 and UK-11 copy-editors

**Conflict.** The house language standard requires zero em dashes. Some cited works have
an em dash inside their *published title*, e.g. Rosenow (2012) "Energy savings
obligations in the UK — a history of change"; the BIS FSI Insights title; a gov.uk
document title. Reproducing the title exactly conflicts with the standard; changing it
touches the reference list.

**Supervisor resolution: convert the glyph, never the words.** In a reference title,
replace the em dash with an en dash (or, where the dash functions as a subtitle
separator, a colon). Authors, year, title wording, journal, volume, pages, DOI and URL
must be untouched. Rationale:

1. Dash normalisation in titles is standard practice across house styles (several
   publishers set these titles with an en dash or colon themselves — the BIS FSI title
   is in fact published with an en dash).
2. The citation remains unambiguously resolvable: the DOI/URL is the identifier, and no
   word changes.
3. The alternative (an em-dash exemption for the reference list) would leave the
   standard unmet on a technicality with no gain in accuracy.

All four agents independently reached this resolution and flagged it rather than acting
silently. Ratified as programme policy; no further per-paper adjudication needed.

**Not covered by this ruling:** en dashes in numeric/date ranges (2021–24, pp. 279–298),
compound author names (Callaway–Sant'Anna), the rural–urban classification, and Unicode
minus signs in negative values (−0.321). These are correct and must be preserved.
