# UK-38 (W3A-6) Stage-0 identification gate, run 2026-07-23

Verdict: MARGINAL. The design exists in the downloaded data and proceeds, with
three named thin points recorded below. No user-side unblock is required.

Script: code/00_stage0.py (deterministic, no randomness). Machine-readable
results: results/stage0.json. Data: ESRB warnings/recommendations index pages
and Eurostat ilc_mdes06 and prc_hpi_a downloaded open at this gate (about
1.2 MB, see data/raw/MANIFEST.md); EBA transparency panel on disk from the
UK-19 gate (referenced in place).

Verification re-run, same day: all four raw-file sha256 checksums match the
manifest, the script re-ran end to end in the shared venv, and the regenerated
results/stage0.json is byte-identical to the committed one. Full printed
output preserved in results/stage0_run.log. One prose sign slip in check 3
(the 2021-2024 HPI conditioner) corrected against the computed value.

## Check 1: the ESRB RRE acts register (complete, parsed from the legal acts pages)

26 country-specific residential real estate acts parsed from the ESRB's own
index pages, with identifier, instrument, adoption date and publication date:

- 2016: warnings to AT, BE, DK, FI, LU, NL, SE, GB (ESRB/2016/05-12; adopted
  22 September 2016, published 28 November 2016).
- 2019: warnings to CZ, DE, FR, IS, NO (ESRB/2019/10-14); recommendations to
  BE, DK, FI, LU, NL, SE (ESRB/2019/04-09); adopted 27 June 2019, published
  23 September 2019.
- 2021/22: warnings to BG, HR, HU, LI, SK (ESRB/2021/12-16, adopted and
  published 2 December 2021); recommendations to AT, DE (ESRB/2021/10-11,
  adopted 2 December 2021, published 11 February 2022).

This matches the scout specification exactly (8, 5+6, 5+2). Warned union
(any pre-shock RRE act): 18 countries. Non-warned EEA+UK controls: 13
(CY EE ES GR IE IT LT LV MT PL PT RO SI). Every act pre-dates the 2022
tightening, so the assignment is fixed before the shock window.

## Check 2: open realised-distress outcome series 2022-26, warned and controls

Two independent measurement systems, both open:

A. EBA transparency panel (on disk): IRB retail exposures secured by real
estate property (exposure class 406), of-which-defaulted share by counterparty
country, aggregated over reporting banks. Established at this gate: items
2520505/2520515 (vintage-prefixed) carry this split by country in all six
vintages; the STA leg (class 501) has no defaulted-by-country split, so the
outcome is IRB-only by construction (recorded; the large mortgage books of the
EBA sample are IRB). Panel: 22 contiguous quarters 2020-03 through 2025-06,
26 counterparty countries, 544 country-quarter cells. Countries with both the
2021-12 baseline and the 2025-06 endpoint: 24 of 31 (15 of 18 warned, 9 of 13
controls; missing CY GR HR IS LI MT SI). Thin cells flagged: BG (2 banks,
under EUR 0.1bn); HU (3 banks, EUR 2.2bn).

B. Eurostat EU-SILC arrears on mortgage or rent (ilc_mdes06): 28 of 31
countries with a 2021 base and a 2022+ endpoint, all reaching survey year
2025 (missing GB IS LI; GB is covered by the EBA panel and by MLAR on disk).

Union coverage: 29 of 31 universe countries, 16 of 18 warned. IS and LI have
no outcome series at this gate (thin point 2 below).

## Check 3: first-cut contingency table, the confounder, the matching sketch

EBA defaulted-share change 2021Q4 to 2025Q2 (deteriorated = any rise):

|            | deteriorated | not | share |
|---|---|---|---|
| warned     | 8 | 7 | 0.53 |
| controls   | 1 | 8 | 0.11 |

Fisher exact OR 9.14, p 0.080. At a 25bp threshold: 3/15 vs 0/9, p 0.266.
Continuous first cut: warned median change +0.02pp vs control median -0.49pp,
Mann-Whitney p 0.007. SILC arrears change 2021 to 2025: warned 6/15
deteriorated vs controls 3/13 (Fisher p 0.435); warned median +0.0pp vs
control median -0.5pp, Mann-Whitney p 0.127. The two systems agree in sign;
only the EBA continuous cut is individually significant at this stage.

The obvious confounder, named and measured. Warnings target credit-fuelled
booms, so warned status is selected, not assigned. On 2015-2021 house price
growth (prc_hpi_a) the selection is visible but mild: warned median +50.2 pct
vs control median +46.9 pct (Mann-Whitney p 0.390), and 11 of 12 controls lie
inside the warned common support [10.5, 108.0] pct, so matching on boom
intensity is feasible with almost no support loss. The confounder that
actually bites in the first cut is different and is recorded as a G2
obligation: the control group is dominated by GFC-legacy high-NPL countries
still running down defaulted stock (control median starting share 2.38 pct vs
warned 0.88 pct, from the per-country table in the gate output), so the raw
warned-vs-control difference in changes is entangled with mean reversion from
different starting levels. The G2 attack must recompute the differential
conditional on the starting level (or on entry cohorts) before any headline
is written; the p 0.007 first cut is an existence proof of measurable
variation, not a result. Matching sketch: stratify or match on (i) 2015-2021
HPI growth, (ii) starting defaulted-share level, (iii) the 2021-2024
house-price path as the shock-size conditioner (warned median +11.3 pct
nominal HPI change vs control +25.2 pct on the same index scale; the two
groups received very different post-2021 price paths, exactly as the
pre-specified attack anticipated; sign corrected at the verification re-run,
which had earlier read -11.3 pct where the computed value is +11.3 pct
nominal growth, so warned countries saw the weaker price path, not an
absolute correction).

## Check 4: power, and whether an honest null is informative

At realised group sizes (alpha 0.05 two-sided, 80 pct power):

(Withdrawn at protocol v2. The line below records what Stage 0 planned; the claim built on it is retired and appears nowhere in the manuscript.)
- Binary contingency, EBA (15 vs 9, control deterioration share 0.11): MDE
  +0.46, i.e. the warned deterioration share is detectable only above 0.57.
  SILC (15 vs 13, base 0.23): MDE +0.47. The binary design is honest but
  structurally underpowered: a null in the contingency table is NOT
  informative and the table can only ever be descriptive furniture.
- Continuous, EBA (cross-country sd 1.12pp): MDE 1.32pp difference in mean
  change. SILC (sd 0.87pp): MDE 0.92pp. These MDEs are the size of the
  realised cross-country spread, so a continuous null IS informative: it
  would exclude warned/unwarned differences as large as the actual dispersion
  of outcomes across Europe.
(Withdrawn at protocol v2. The line below records what Stage 0 planned; the claim built on it is retired and appears nowhere in the manuscript.)
- Rank design at union coverage (n 29): minimum detectable Spearman rho 0.55.
  Informative only against strong rank agreement; stated as such.

Conclusion on the gate question: an honest null is informative in the
continuous and (marginally) rank designs, and uninformative in the binary
design; the paper's null claims must be scoped to the former. This is the
honest-null-with-MDE shape the scout pre-accepted.

## Verdict reasoning

MARGINAL, proceed. All four named checks exist on real data: the register is
complete and exactly as specified (26 acts, 18 warned countries, all
pre-shock); two independent open outcome systems cover 16 of 18 warned
countries and 13 of 13 controls between them; the contingency table, the
selection confounder and a feasible matching strategy are computed; the MDEs
are computed and the informative-null boundary is drawn. The three thin
points, exactly:

1. Binary-arm power. MDE of roughly +0.46 on the deterioration share means
   the headline can never rest on the contingency table; the abstract
   statistic must be the continuous (or rank) conditional differential.
2. Coverage of the warned register is 16 of 18. IS has neither an EBA cell at
   both endpoints nor recent SILC delivery; LI has neither system at all. G1
   must attempt open national series (Central Bank of Iceland financial
   stability data for IS; LI has no comparable open register and would be
   recorded as a documented exclusion, shrinking the warned set to 17).
3. The EBA outcome is an EBA-sample, IRB-only proxy for national RRE
   distress, with two thin cells (BG under EUR 0.1bn, 2 banks; HU EUR 2.2bn,
   3 banks). Cell mass and bank counts must be carried into every table, and
   the SILC substitution test (pre-specified attack ii) is load-bearing, not
   decorative.

No blocker: nothing here needs a registration, an account, or any user-side
action.

## G1 obligations set by this gate

- ECB MFI lending-rate pass-through and BIS DSR conditioners; the
  experienced-shock conditioning is required before any differential is
  quoted (pre-specified attack i).
- Scoreboard indicator vintages as-of warning dates (hindsight-leakage check
  named in the scout file); confirm the ESRB risk dashboard archive depth.
- IS national outcome series; LI exclusion memo if irrecoverable; GB SILC gap
  covered by MLAR (on disk).
- Starting-level/mean-reversion conditioning design (from check 3); entry
  cohort construction on the EBA panel.
- ESRB follow-up compliance reports digitised for the RQ3 self-defeating
  prophecy bounds.
- G3 novelty re-scan (binding): no academic ESRB RRE-warning outcome backtest;
  narrow any first claim to exactly what is true.
